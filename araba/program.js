const canvas = document.getElementById("road");
const context = canvas.getContext("2d");
const speedDisplay = document.getElementById("speed");
const distanceDisplay = document.getElementById("distance");
const statusDisplay = document.getElementById("status");
const messageDisplay = document.getElementById("scene-message");
const gearButtons = [...document.querySelectorAll(".gear-button")];
const restartButton = document.getElementById("restart");

const width = canvas.width;
const height = canvas.height;
const horizon = 230;
const groundLevel = 520;
const controls = { gas: false, brake: false, left: false, right: false };
const keys = new Set();
const traffic = [];

let gear = "P";
let speed = 0;
let playerPosition = 0;
let roadDistance = 0;
let tripDistance = 0;
let trafficTimer = 2;
let previousTime = 0;
let crashed = false;
let messageTimer = 0;
let lastDisplayedSpeed = "";
let lastDisplayedDistance = "";
let lastDisplayedStatus = "";

const gearNames = {
    P: "PARK",
    R: "GERİ",
    Y: "YAVAŞ",
    D: "SÜRÜŞ"
};

function roadCurve(t) {
    return Math.sin(roadDistance * 0.00055 + t * 0.8) * 92 * t;
}

function roadCenter(t) {
    return width / 2 + roadCurve(t);
}

function roadHalfWidth(t) {
    return 24 + Math.pow(t, 1.12) * 458;
}

function roadPoint(t, lane = 0) {
    return roadCenter(t) + lane * roadHalfWidth(t);
}

function polygon(points, fillStyle) {
    context.fillStyle = fillStyle;
    context.beginPath();
    context.moveTo(points[0][0], points[0][1]);
    for (let index = 1; index < points.length; index += 1) {
        context.lineTo(points[index][0], points[index][1]);
    }
    context.closePath();
    context.fill();
}

function drawCloud(x, y, scale) {
    context.save();
    context.translate(x, y);
    context.scale(scale, scale);
    context.fillStyle = "rgba(255, 255, 255, 0.48)";
    context.beginPath();
    context.ellipse(0, 7, 34, 9, 0, 0, Math.PI * 2);
    context.ellipse(-17, 3, 17, 11, 0, 0, Math.PI * 2);
    context.ellipse(2, -3, 20, 15, 0, 0, Math.PI * 2);
    context.ellipse(20, 3, 16, 10, 0, 0, Math.PI * 2);
    context.fill();
    context.restore();
}

function drawLandscape() {
    const sky = context.createLinearGradient(0, 0, 0, height);
    sky.addColorStop(0, "#83c7dc");
    sky.addColorStop(0.52, "#d4e5d7");
    sky.addColorStop(1, "#b9c9a0");
    context.fillStyle = sky;
    context.fillRect(0, 0, width, height);

    const sun = context.createRadialGradient(790, 106, 4, 790, 106, 75);
    sun.addColorStop(0, "rgba(255, 246, 202, 0.88)");
    sun.addColorStop(1, "rgba(255, 246, 202, 0)");
    context.fillStyle = sun;
    context.fillRect(700, 16, 180, 180);
    context.fillStyle = "#fff1bd";
    context.beginPath();
    context.arc(790, 106, 24, 0, Math.PI * 2);
    context.fill();

    drawCloud(200, 98, 0.9);
    drawCloud(570, 145, 0.58);
    drawCloud(920, 72, 0.68);

    polygon([[0, 236], [110, 142], [194, 214], [319, 117], [452, 231], [555, 156], [660, 232], [780, 130], [912, 230], [1000, 174], [1000, 350], [0, 350]], "#94b6ae");
    polygon([[0, 253], [143, 180], [239, 251], [389, 162], [503, 252], [644, 175], [781, 255], [910, 180], [1000, 238], [1000, 355], [0, 355]], "#b2c8b0");

    const grass = context.createLinearGradient(0, horizon, 0, height);
    grass.addColorStop(0, "#8dab78");
    grass.addColorStop(1, "#536e4a");
    context.fillStyle = grass;
    context.fillRect(0, horizon, width, height - horizon);

    const roadPoints = [];
    for (let step = 0; step <= 28; step += 1) {
        const t = step / 28;
        roadPoints.push([roadCenter(t) - roadHalfWidth(t), horizon + t * (height - horizon)]);
    }
    for (let step = 28; step >= 0; step -= 1) {
        const t = step / 28;
        roadPoints.push([roadCenter(t) + roadHalfWidth(t), horizon + t * (height - horizon)]);
    }
    const asphalt = context.createLinearGradient(0, horizon, 0, height);
    asphalt.addColorStop(0, "#555d60");
    asphalt.addColorStop(1, "#333a3e");
    polygon(roadPoints, asphalt);

    for (let index = 0; index < 24; index += 1) {
        const t = ((index * 0.12 - roadDistance * 0.0015) % 1 + 1) % 1;
        if (t < 0.025 || t > 0.98) continue;

        const nextT = Math.min(t + 0.018 + t * 0.008, 1);
        const y = horizon + t * (height - horizon);
        const nextY = horizon + nextT * (height - horizon);
        const edgeWidth = 2 + t * 8;
        polygon([
            [roadPoint(t, -1), y],
            [roadPoint(t, -1) + edgeWidth, y],
            [roadPoint(nextT, -1) + edgeWidth * 1.7, nextY],
            [roadPoint(nextT, -1), nextY]
        ], "#e8d9a6");
        polygon([
            [roadPoint(t, 1) - edgeWidth, y],
            [roadPoint(t, 1), y],
            [roadPoint(nextT, 1), nextY],
            [roadPoint(nextT, 1) - edgeWidth * 1.7, nextY]
        ], "#e8d9a6");
    }

    for (let laneIndex = -1; laneIndex <= 1; laneIndex += 2) {
        for (let index = 0; index < 18; index += 1) {
            const t = ((index * 0.14 - roadDistance * 0.0018) % 1 + 1) % 1;
            if (t < 0.035 || t > 0.98) continue;
            const nextT = Math.min(t + 0.025 + t * 0.012, 1);
            const dashWidth = 1 + t * 4;
            const x1 = roadPoint(t, laneIndex / 3);
            const x2 = roadPoint(nextT, laneIndex / 3);
            polygon([
                [x1 - dashWidth / 2, horizon + t * (height - horizon)],
                [x1 + dashWidth / 2, horizon + t * (height - horizon)],
                [x2 + dashWidth, horizon + nextT * (height - horizon)],
                [x2 - dashWidth, horizon + nextT * (height - horizon)]
            ], `rgba(255, 245, 207, ${0.42 + t * 0.5})`);
        }
    }

    drawRoadside();
}

function drawTree(x, y, scale, pine = false) {
    context.save();
    context.translate(x, y);
    context.scale(scale, scale);
    context.fillStyle = "#655948";
    context.fillRect(-5, -36, 10, 38);
    if (pine) {
        context.fillStyle = "#385d48";
        polygon([[-22, -30], [0, -76], [22, -30]], "#3d684d");
        polygon([[-17, -45], [0, -87], [17, -45]], "#487654");
    } else {
        context.fillStyle = "#477553";
        context.beginPath();
        context.arc(-10, -49, 18, 0, Math.PI * 2);
        context.arc(9, -53, 21, 0, Math.PI * 2);
        context.arc(0, -66, 20, 0, Math.PI * 2);
        context.fill();
    }
    context.restore();
}

function drawRoadside() {
    for (let index = 0; index < 9; index += 1) {
        const t = ((index * 0.19 - roadDistance * 0.00085) % 1 + 1) % 1;
        if (t < 0.08 || t > 0.96) continue;
        const y = horizon + t * (height - horizon);
        const scale = 0.18 + t * 1.16;
        const offset = roadHalfWidth(t) + 35 * scale;
        const kind = index % 3 === 0;
        drawTree(roadCenter(t) - offset, y, scale, kind);
        drawTree(roadCenter(t) + offset, y, scale, kind);
    }

    for (let index = 0; index < 7; index += 1) {
        const t = ((index * 0.22 - roadDistance * 0.001) % 1 + 1) % 1;
        if (t < 0.12 || t > 0.95) continue;
        const y = horizon + t * (height - horizon);
        const scale = 0.16 + t * 0.65;
        const offset = roadHalfWidth(t) + 24 * scale;
        [-1, 1].forEach((side) => {
            const x = roadCenter(t) + offset * side;
            context.fillStyle = "#727f7c";
            context.fillRect(x - 2 * scale, y - 45 * scale, 4 * scale, 45 * scale);
            context.fillStyle = "#f4edd4";
            context.fillRect(x - 5 * scale, y - 44 * scale, 10 * scale, 10 * scale);
        });
    }
}

function drawCar(centerX, bottomY, scale, color, player = false, steer = 0) {
    context.save();
    context.translate(centerX + (player ? steer * 10 : 0), bottomY);
    context.scale(scale, scale);

    context.fillStyle = "rgba(12, 19, 20, 0.34)";
    context.beginPath();
    context.ellipse(0, -4, 78, 16, 0, 0, Math.PI * 2);
    context.fill();

    context.fillStyle = "#20272a";
    context.fillRect(-69, -38, 21, 40);
    context.fillRect(48, -38, 21, 40);
    context.fillStyle = "#485258";
    context.fillRect(-65, -32, 13, 26);
    context.fillRect(52, -32, 13, 26);

    const body = context.createLinearGradient(0, -106, 0, -5);
    body.addColorStop(0, player ? "#ff8b67" : color);
    body.addColorStop(0.34, color);
    body.addColorStop(0.72, player ? "#d94334" : color);
    body.addColorStop(1, player ? "#9e2929" : "#29343a");
    context.fillStyle = body;
    context.beginPath();
    context.moveTo(-62, -24);
    context.lineTo(-72, -43);
    context.lineTo(-68, -69);
    context.lineTo(-53, -78);
    context.lineTo(-42, -105);
    context.quadraticCurveTo(-35, -115, -18, -116);
    context.lineTo(22, -116);
    context.quadraticCurveTo(39, -113, 47, -99);
    context.lineTo(62, -76);
    context.lineTo(72, -62);
    context.lineTo(74, -36);
    context.lineTo(63, -22);
    context.quadraticCurveTo(0, -8, -63, -22);
    context.closePath();
    context.fill();

    context.fillStyle = "#17232a";
    context.beginPath();
    context.moveTo(-43, -82);
    context.lineTo(-31, -105);
    context.quadraticCurveTo(-28, -110, -18, -110);
    context.lineTo(-3, -110);
    context.lineTo(-3, -82);
    context.closePath();
    context.fill();
    context.beginPath();
    context.moveTo(3, -110);
    context.lineTo(20, -110);
    context.quadraticCurveTo(30, -108, 36, -98);
    context.lineTo(46, -82);
    context.lineTo(3, -82);
    context.closePath();
    context.fill();

    context.strokeStyle = "rgba(255, 255, 255, 0.42)";
    context.lineWidth = 2;
    context.beginPath();
    context.moveTo(0, -80);
    context.lineTo(0, -24);
    context.stroke();

    context.fillStyle = "#fff2c6";
    context.beginPath();
    context.roundRect(-63, -59, 13, 8, 3);
    context.roundRect(50, -59, 13, 8, 3);
    context.fill();
    context.fillStyle = "#8d1e22";
    context.fillRect(-57, -34, 15, 7);
    context.fillRect(42, -34, 15, 7);
    context.fillStyle = "rgba(255, 255, 255, 0.35)";
    context.fillRect(-48, -72, 96, 2);
    context.fillStyle = "#4a5154";
    context.fillRect(-20, -21, 40, 4);
    context.fillStyle = "#c8d0d0";
    context.fillRect(-8, -20, 16, 2);

    if (player) {
        context.fillStyle = "#f9d879";
        context.beginPath();
        context.roundRect(-54, -13, 12, 3, 1);
        context.roundRect(42, -13, 12, 3, 1);
        context.fill();
    }

    context.restore();
}

function drawTraffic() {
    const sortedTraffic = [...traffic].sort((a, b) => a.progress - b.progress);
    sortedTraffic.forEach((car) => {
        const t = car.progress;
        const scale = 0.14 + t * 0.68;
        const centerX = roadPoint(t, car.lane * 0.48);
        const bottomY = horizon + t * (groundLevel - horizon);
        drawCar(centerX, bottomY, scale, car.color);
    });
}

function drawScene() {
    drawLandscape();
    drawTraffic();

    const centerX = roadPoint(1, playerPosition * 0.72);
    const lean = controls.left ? -1 : controls.right ? 1 : 0;
    drawCar(centerX, 590, 1.13, "#e64e3c", true, lean);

    const vignette = context.createRadialGradient(width / 2, height / 2, 170, width / 2, height / 2, 680);
    vignette.addColorStop(0, "rgba(0, 0, 0, 0)");
    vignette.addColorStop(1, "rgba(8, 19, 24, 0.22)");
    context.fillStyle = vignette;
    context.fillRect(0, 0, width, height);
}

function showMessage(text, duration = 0) {
    messageDisplay.textContent = text;
    messageDisplay.classList.remove("is-hidden");
    messageTimer = duration;
}

function setGear(nextGear) {
    if (nextGear === gear) return;
    if (nextGear === "P" && Math.abs(speed) > 3) {
        showMessage("Park etmeden önce aracı tamamen durdur", 1.7);
        return;
    }
    if (nextGear === "R" && speed > 5) {
        showMessage("Geri vitese geçmek için önce dur", 1.7);
        return;
    }
    if ((nextGear === "D" || nextGear === "Y") && speed < -5) {
        showMessage("İleri vitese geçmek için önce dur", 1.7);
        return;
    }

    gear = nextGear;
    gearButtons.forEach((button) => {
        const selected = button.dataset.gear === gear;
        button.classList.toggle("is-active", selected);
        button.setAttribute("aria-pressed", String(selected));
    });

    if (gear === "P") {
        showMessage("Park modu · yola çıkmak için D veya Y seç", 2);
    } else if (gear === "R") {
        showMessage("Geri vites seçildi · çevreni kontrol et", 2);
    } else if (gear === "Y") {
        showMessage("Yavaş vites · kontrollü sürüş modu", 2);
    } else {
        showMessage("Sürüş modu hazır · gaza bas", 1.4);
    }
}

function resetGame() {
    gear = "P";
    speed = 0;
    playerPosition = 0;
    roadDistance = 0;
    tripDistance = 0;
    trafficTimer = 2;
    traffic.length = 0;
    crashed = false;
    Object.keys(controls).forEach((key) => {
        controls[key] = false;
    });
    gearButtons.forEach((button) => {
        const selected = button.dataset.gear === gear;
        button.classList.toggle("is-active", selected);
        button.setAttribute("aria-pressed", String(selected));
    });
    showMessage("Vites seç, gaza bas ve yola çık");
    updateDashboard();
}

function updateDashboard() {
    const speedText = String(Math.round(Math.abs(speed))).padStart(3, "0");
    const distanceText = tripDistance.toFixed(2);
    const statusText = crashed ? "KAZA" : gearNames[gear];

    if (speedText !== lastDisplayedSpeed) {
        speedDisplay.textContent = speedText;
        lastDisplayedSpeed = speedText;
    }
    if (distanceText !== lastDisplayedDistance) {
        distanceDisplay.innerHTML = `${distanceText} <small>KM</small>`;
        lastDisplayedDistance = distanceText;
    }
    if (statusText !== lastDisplayedStatus) {
        statusDisplay.textContent = statusText;
        lastDisplayedStatus = statusText;
    }
}

function moveTowards(value, target, amount) {
    if (value < target) return Math.min(value + amount, target);
    if (value > target) return Math.max(value - amount, target);
    return target;
}

function spawnTraffic() {
    const colors = ["#4c8c9d", "#d9a94f", "#71816b", "#6574a1", "#e7e2d7"];
    const lanes = [-0.66, 0, 0.66];
    const lane = lanes[Math.floor(Math.random() * lanes.length)];
    traffic.push({
        lane,
        progress: 0.02,
        color: colors[Math.floor(Math.random() * colors.length)]
    });
}

function updateTraffic(deltaTime) {
    if ((gear === "D" || gear === "Y") && speed > 45) {
        trafficTimer -= deltaTime;
        if (trafficTimer <= 0) {
            spawnTraffic();
            trafficTimer = 2.8 + Math.random() * 2;
        }
    }

    traffic.forEach((car) => {
        car.progress += deltaTime * Math.max(speed, 0) / 650;
    });

    const hit = traffic.some((car) => (
        car.progress > 0.87
        && car.progress < 0.99
        && Math.abs(playerPosition * 0.72 - car.lane * 0.48) < 0.24
    ));

    if (hit) {
        crashed = true;
        speed = 0;
        controls.gas = false;
        controls.brake = false;
        showMessage("Çarpışma! Yeniden başlatmak için ↻ tuşuna bas");
        return;
    }

    for (let index = traffic.length - 1; index >= 0; index -= 1) {
        if (traffic[index].progress > 1.1) traffic.splice(index, 1);
    }
}

function update(deltaTime) {
    if (messageTimer > 0) {
        messageTimer -= deltaTime;
        if (messageTimer <= 0 && !crashed) {
            messageDisplay.classList.add("is-hidden");
        }
    }

    if (crashed) return;

    let targetSpeed = 0;
    if (gear === "D" && controls.gas) targetSpeed = 230;
    if (gear === "Y" && controls.gas) targetSpeed = 95;
    if (gear === "R" && controls.gas) targetSpeed = -65;
    if (controls.brake) targetSpeed = 0;

    let acceleration = controls.brake ? 150 : 66;
    if ((gear === "D" || gear === "Y" || gear === "R") && controls.gas && !controls.brake) {
        acceleration = gear === "Y" ? 48 : 78;
    }
    if (!controls.gas && !controls.brake) acceleration = 22;
    speed = moveTowards(speed, targetSpeed, acceleration * deltaTime);

    const steering = Number(controls.right) - Number(controls.left);
    const steeringFactor = 0.36 + Math.min(Math.abs(speed) / 190, 1) * 0.54;
    playerPosition += steering * steeringFactor * deltaTime * (speed < 0 ? -1 : 1);
    playerPosition = Math.max(-0.88, Math.min(0.88, playerPosition));

    roadDistance += speed * deltaTime * 2.8;
    if (speed > 0) {
        tripDistance += speed * deltaTime / 3600;
    }

    if (Math.abs(playerPosition) > 0.72 && Math.abs(speed) > 35) {
        speed = moveTowards(speed, 0, 45 * deltaTime);
    }

    updateTraffic(deltaTime);
    updateDashboard();
}

function frame(time) {
    const deltaTime = Math.min((time - previousTime) / 1000 || 0, 0.04);
    previousTime = time;
    update(deltaTime);
    drawScene();
    requestAnimationFrame(frame);
}

function setControl(control, pressed, button) {
    controls[control] = pressed;
    if (button) button.classList.toggle("is-pressed", pressed);
}

document.addEventListener("keydown", (event) => {
    const key = event.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(key)) {
        event.preventDefault();
    }
    keys.add(key);
    if (key === "w" || key === "arrowup" || key === " ") controls.gas = true;
    if (key === "s" || key === "arrowdown") controls.brake = true;
    if (key === "a" || key === "arrowleft") controls.left = true;
    if (key === "d" || key === "arrowright") controls.right = true;
    if (!event.repeat && ["1", "2", "3", "4"].includes(key)) {
        setGear({ "1": "P", "2": "R", "3": "Y", "4": "D" }[key]);
    }
});

document.addEventListener("keyup", (event) => {
    const key = event.key.toLowerCase();
    keys.delete(key);
    if (key === "w" || key === "arrowup" || key === " ") controls.gas = false;
    if (key === "s" || key === "arrowdown") controls.brake = false;
    if (key === "a" || key === "arrowleft") controls.left = false;
    if (key === "d" || key === "arrowright") controls.right = false;
});

window.addEventListener("blur", () => {
    keys.clear();
    Object.keys(controls).forEach((key) => {
        controls[key] = false;
    });
    document.querySelectorAll(".control-button.is-pressed").forEach((button) => {
        button.classList.remove("is-pressed");
    });
});

gearButtons.forEach((button) => {
    button.addEventListener("click", () => setGear(button.dataset.gear));
});

document.querySelectorAll(".control-button").forEach((button) => {
    const control = button.dataset.control;
    button.addEventListener("pointerdown", (event) => {
        event.preventDefault();
        button.setPointerCapture(event.pointerId);
        setControl(control, true, button);
    });
    button.addEventListener("pointerup", () => setControl(control, false, button));
    button.addEventListener("pointercancel", () => setControl(control, false, button));
    button.addEventListener("lostpointercapture", () => setControl(control, false, button));
});

restartButton.addEventListener("click", resetGame);

resetGame();
requestAnimationFrame(frame);
