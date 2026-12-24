"use strict";

// Simulator. Values and formulas mirror libs/ToneOS/src/main.cpp and ToneController.cpp.
const MODES = [
  { name: "Volume", level: 65, rgb: [255, 255, 180] },
  { name: "Bass", level: 40, rgb: [138, 43, 226] },
  { name: "Treble", level: 55, rgb: [255, 130, 20] },
];
const LED_COUNT = 13;
const RING = { x: 300, y: 290, radius: 270, start: 135, sweep: 270 };

function startSimulator(hero) {
  const ring = hero.querySelector(".ring");
  const leds = hero.querySelector(".leds");
  const status = hero.querySelector("[role=status]");
  const packet = hero.querySelector(".packet-body");
  let active = 0;

  for (let i = 0; i < LED_COUNT; i++) {
    // Inset the first and last LED from the ends of the track.
    const angle = (RING.start + 8 + (i / (LED_COUNT - 1)) * (RING.sweep - 16)) * Math.PI / 180;
    const led = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    led.setAttribute("cx", RING.x + RING.radius * Math.cos(angle));
    led.setAttribute("cy", RING.y + RING.radius * Math.sin(angle));
    led.setAttribute("r", 9);
    leds.append(led);
  }

  function render() {
    const { name, level } = MODES[active];
    const lit = Math.min(LED_COUNT, Math.ceil(level / 100 * (LED_COUNT + 1)));
    [...leds.children].forEach((led, i) => led.classList.toggle("lit", i < lit));
    hero.dataset.mode = name;
    hero.querySelector(".reading-value").textContent = level;
    hero.querySelector(".reading-mode").textContent = name;
    ring.setAttribute("aria-label", `${name} level`);
    ring.setAttribute("aria-valuenow", level);
  }

  function setLevel(value) {
    const mode = MODES[active];
    const level = Math.max(0, Math.min(100, Math.round(value)));
    if (level === mode.level) return;
    mode.level = level;
    const [r, g, b] = mode.rgb;
    packet.textContent =
      `{"mode": "${mode.name}", "value": "${level}", "r": "${r}", "g": "${g}", "b": "${b}"}`;
    render();
  }

  function levelAt(event) {
    const box = ring.getBoundingClientRect();
    const x = (event.clientX - box.left) / box.width * 600 - RING.x;
    const y = (event.clientY - box.top) / box.height * 560 - RING.y;
    const angle = (Math.atan2(y, x) * 180 / Math.PI - RING.start + 720) % 360;
    if (angle <= RING.sweep) return angle / RING.sweep * 100;
    // In the gap, hold the nearer end.
    return angle < RING.sweep + (360 - RING.sweep) / 2 ? 100 : 0;
  }

  ring.addEventListener("pointerdown", (event) => {
    ring.setPointerCapture(event.pointerId);
    setLevel(levelAt(event));
  });
  ring.addEventListener("pointermove", (event) => {
    if (!ring.hasPointerCapture(event.pointerId)) return;
    const next = levelAt(event);
    // Do not jump between 0 and 100 when the pointer crosses the gap.
    if (Math.abs(next - MODES[active].level) < 60) setLevel(next);
  });
  ring.addEventListener("keydown", (event) => {
    const level = MODES[active].level;
    const next = {
      ArrowRight: level + 1, ArrowUp: level + 1, ArrowLeft: level - 1, ArrowDown: level - 1,
      PageUp: level + 10, PageDown: level - 10, Home: 0, End: 100,
    }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    setLevel(next);
  });
  hero.querySelector(".saddle").addEventListener("click", () => {
    active = (active + 1) % MODES.length;
    render();
    status.textContent = `${MODES[active].name} mode, level ${MODES[active].level}`;
  });

  render();
}

function startBoardPicker(fieldset) {
  const targets = document.querySelectorAll("[data-devkit]");
  const apply = () => {
    const board = fieldset.querySelector("input:checked").value;
    targets.forEach((target) => { target.textContent = target.dataset[board]; });
  };
  fieldset.addEventListener("change", apply);
  // Browsers can restore the previous choice on reload.
  apply();
}

function addCopyButtons() {
  if (!navigator.clipboard) return;
  document.querySelectorAll(".steps pre, .prose pre").forEach((pre) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy";
    button.textContent = "Copy";
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(pre.querySelector("code").textContent.trim());
        button.textContent = "Copied";
      } catch {
        button.textContent = "Copy failed";
      }
      setTimeout(() => { button.textContent = "Copy"; }, 2000);
    });
    const wrap = document.createElement("div");
    wrap.className = "code";
    pre.replaceWith(wrap);
    wrap.append(pre, button);
  });
}

const hero = document.getElementById("simulator");
if (hero) startSimulator(hero);
const boards = document.querySelector(".boards");
if (boards) startBoardPicker(boards);
addCopyButtons();
