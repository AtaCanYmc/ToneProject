//
// Created by Ata Can Yaymacı on 4.05.2025.
//

#include "BluetoothController.h"

/**
 * @brief Parses a "vol:<number>" message from the host.
 * @return Volume limited to 0-100, or -1 if the message is not valid.
 */
static int parseHostVolume(const std::string &message) {
    static const char prefix[] = "vol:";
    const size_t prefixLength = sizeof(prefix) - 1;
    if (message.compare(0, prefixLength, prefix) != 0) return -1;

    const char *number = message.c_str() + prefixLength;
    if (*number != '-' && !isdigit((unsigned char) *number)) return -1;

    char *end;
    const long value = strtol(number, &end, 10);
    if (end == number || end != message.c_str() + message.length()) return -1;
    return value < 0 ? 0 : value > 100 ? 100 : (int) value;
}

/**
 * @brief BluetoothController handles Bluetooth Low Energy (BLE) communication.
 * It initializes the BLE server, manages connections, and sends/receives data.
 * @param deviceName Name of the Bluetooth device.
 */
BluetoothController::BluetoothController(const String &deviceName)
    : _deviceName(deviceName), _isConnected(false), _hasClient(false),
      _bleServer(nullptr), _bleAdvertising(nullptr), _bleService(nullptr), _bleCharacteristic(nullptr) {
}

/**
 * @brief Initializes the Bluetooth device and starts advertising.
 * This method sets up the BLE service and characteristic and starts advertising.
 */
void BluetoothController::begin() {
    BLEDevice::init(_deviceName.c_str());

    _bleServer = BLEDevice::createServer();
    _bleServer->setCallbacks(new MyServerCallbacks(this));

    _bleService = _bleServer->createService(SERVICE_UUID);

    _bleCharacteristic = _bleService->createCharacteristic(
        CHARACTERISTIC_UUID,
        BLECharacteristic::PROPERTY_READ |
        BLECharacteristic::PROPERTY_NOTIFY |
        BLECharacteristic::PROPERTY_WRITE
    );

    _bleCharacteristic->addDescriptor(new BLE2902());
    _bleCharacteristic->setCallbacks(new MyCharacteristicCallbacks(this));
    _bleCharacteristic->setValue("Ready");
    _bleService->start();

    _bleAdvertising = BLEDevice::getAdvertising();
    _bleAdvertising->addServiceUUID(SERVICE_UUID);
    _bleAdvertising->start();
}

/**
 * @brief Restarts advertising after a client disconnects.
 * The BLE library does not do this by itself.
 */
void BluetoothController::update() {
    if (_restartAdvertising.exchange(false)) {
        BLEDevice::startAdvertising();
        Serial.println("[BLE] - Advertising again.");
    }
}

/**
 * @brief Logs a message in JSON format.
 * @param message The message to log.
 */
void BluetoothController::log(const String &message) {
    Serial.println(message);
}

/**
 * @brief Logs a key-value pair in JSON format.
 * @param key The key of the data.
 * @param value The value of the data.
 */
void BluetoothController::log(const String &key, const String &value) {
    String message = "{\"" + key + "\": \"" + value + "\"}";
    Serial.println(message);
}

/**
 * @brief Logs multiple key-value pairs in JSON format.
 * @param kvp Array of key-value pairs.
 * @param numKVP Number of key-value pairs.
 */
void BluetoothController::log(const KVP *kvp, int numKVP) {
    String message = "{";
    for (int i = 0; i < numKVP; i++) {
        message += "\"" + String(kvp[i].key) + "\": \"" + String(kvp[i].value) + "\"";
        if (i < numKVP - 1) {
            message += ", ";
        }
    }
    message += "}";
    Serial.println(message);
}

/**
 * @brief Connects to the BLE device.
 * This method starts advertising the BLE service and makes the device discoverable.
 */
void BluetoothController::connect() {
    if (!_isConnected) {
        _bleServer->startAdvertising();
        Serial.println("[BLE] - Bluetooth device is now discoverable.");
    }
}

/**
 * @brief Disconnects from the BLE device.
 * This method stops advertising the BLE service and makes the device undiscoverable.
 */
void BluetoothController::disconnect() {
    if (_isConnected) {
        _bleAdvertising->stop();
        Serial.println("[BLE] - Bluetooth device is no longer discoverable.");
    }
}

/**
 * @brief Sends data over BLE.
 * @param kvp Array of key-value pairs to send.
 * @param numKVP Number of key-value pairs.
 */
void BluetoothController::sendData(const KVP *kvp, int numKVP) {
    String message = "{";
    for (int i = 0; i < numKVP; i++) {
        message += "\"" + String(kvp[i].key) + "\": \"" + String(kvp[i].value) + "\"";
        if (i < numKVP - 1) {
            message += ", ";
        }
    }
    message += "}";
    _bleCharacteristic->setValue(message.c_str());
    _bleCharacteristic->notify();
}

/**
 * @brief Takes the last volume written by the host, if there is a new one.
 * @return Volume from 0 to 100, or -1 if nothing new was written.
 */
int BluetoothController::takeHostVolume() {
    return _hostVolume.exchange(-1);
}

/**
 * @brief Checks if the device is connected.
 * @return true if connected, false otherwise.
 */
bool BluetoothController::isConnected() const {
    return _isConnected;
}

/**
 * @brief Callback for BLE server connection events.
 * This class handles the connection and disconnection events of the BLE server.
 */
void BluetoothController::MyServerCallbacks::onConnect(BLEServer *pServer) {
    _controller->_isConnected = true;
    _controller->_hasClient = true;
    Serial.println("Client connected.");
}

/**
 * @brief Callback for BLE server disconnection events.
 * This class handles the disconnection event of the BLE server.
 */
void BluetoothController::MyServerCallbacks::onDisconnect(BLEServer *pServer) {
    _controller->_isConnected = false;
    _controller->_hasClient = false;
    _controller->_restartAdvertising = true;
    Serial.println("[BLE] - Client disconnected.");
}

/**
 * @brief Callback for host writes to the characteristic.
 * Runs in the BLE task, so it only stores the volume for the main loop.
 */
void BluetoothController::MyCharacteristicCallbacks::onWrite(BLECharacteristic *pCharacteristic) {
    const int volume = parseHostVolume(pCharacteristic->getValue());
    if (volume >= 0) {
        _controller->_hostVolume = volume;
    }
}

// End of BluetoothController.cpp
