const canvas = document.getElementById("world");
const ctx = canvas.getContext("2d");
const map = document.getElementById("minimap");
const mapCtx = map.getContext("2d");
const size = 22;
const tileW = 30;
const tileH = 16;
const blockH = 14;
const saveKey = "blok-dunyasi-kayit-v1";
const blocks = {
    bedrock: ["#555b55", "#343b36", "#424942"],
    grass: ["#79bd59", "#80583c", "#68452f"],
    dirt: ["#9a7049", "#765139", "#684630"],
    stone: ["#999e96", "#686e69", "#777d76"],
    log: ["#a87943", "#60432b", "#79552f"],
    leaves: ["#65a854", "#40723d", "#4b8444"],
    planks: ["#d0aa69", "#9d7849", "#b28b51"],
    brick: ["#c77d5d", "#874e3b", "#a45e44"],
    iron: ["#c7c1ad", "#77786f", "#96958a"]
};
const slotTypes = ["grass", "dirt", "stone", "log", "planks", "brick"];
const inventory = { grass: 20, dirt: 28, stone: 18, log: 8, leaves: 0, planks: 0, brick: 0, iron: 0 };
const player = { x: 11, z: 11, energy: 100, jump: 0 };
let world = [];
let selected = "grass";
let target = null;
let toastTimer = 0;
let worldTime = 0;
let lastTime = 0;
let uiTimer = 0;
let mapDirty = true;

function terrainHeight(x, z) {
    return Math.max(1, Math.min(5, Math.round(2.5 + Math.sin(x * 0.39) * 1.15 + Math.cos(z * 0.31) * 1.1 + Math.sin((x + z) * 0.2) * 0.7)));
}

function newWorld() {
    world = Array.from({ length: size }, (_, x) => Array.from({ length: size }, (_, z) => {
        const height = terrainHeight(x, z);
        const column = ["bedrock"];
        for (let y = 1; y < height; y += 1) {
            column.push(y < height - 2 ? (Math.random() < 0.07 ? "iron" : "stone") : "dirt");
        }
        column.push("grass");
        return column;
    }));

    for (let x = 2; x < size - 2; x += 1) {
        for (let z = 2; z < size - 2; z += 1) {
            if (Math.random() > 0.055 || (Math.abs(x - 11) < 3 && Math.abs(z - 11) < 3)) continue;
            const column = world[x][z];
            if (column[column.length - 1] !== "grass") continue;
            column.push("log", "log", "log");
            for (let dx = -1; dx <= 1; dx += 1) {
                for (let dz = -1; dz <= 1; dz += 1) {
                    if (Math.abs(dx) + Math.abs(dz) < 3 && x + dx > 0 && z + dz > 0) {
                        world[x + dx][z + dz].push("leaves");
                    }
                }
            }
        }
    }

    player.x = 11;
    player.z = 11;
    player.energy = 100;
    worldTime = 0;
    mapDirty = true;
    renderInventory();
    showToast("Yeni dünya oluşturuldu");
}

function project(x, z, y) {
    const surface = world[player.x]?.[player.z]?.length || 1;
    return [
        canvas.width / 2 + (x - player.x - z + player.z) * tileW / 2,
        390 + ((x - player.x) + (z - player.z)) * tileH / 2 - (y - surface) * blockH
    ];
}

function face(points, color) {
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.moveTo(points[0][0], points[0][1]);
    points.slice(1).forEach(([x, y]) => ctx.lineTo(x, y));
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = "rgba(25, 35, 26, 0.16)";
    ctx.lineWidth = 0.7;
    ctx.stroke();
}

function drawBlock(x, z, y, type) {
    const [sx, sy] = project(x, z, y + 1);
    const top = [ [sx, sy], [sx + tileW / 2, sy + tileH / 2], [sx, sy + tileH], [sx - tileW / 2, sy + tileH / 2] ];
    const colors = blocks[type] || blocks.stone;
    face([top[3], top[2], [top[2][0], top[2][1] + blockH], [top[3][0], top[3][1] + blockH]], colors[1]);
    face([top[1], top[2], [top[2][0], top[2][1] + blockH], [top[1][0], top[1][1] + blockH]], colors[2]);
    face(top, colors[0]);
    if (type === "grass") {
        ctx.fillStyle = "rgba(230,255,190,.18)";
        ctx.fillRect(sx - 3, sy + 7, 6, 1);
    }
}

function drawPlayer() {
    const [x, y] = project(player.x, player.z, world[player.x][player.z].length);
    const hop = Math.sin((1 - player.jump) * Math.PI) * 20;
    ctx.fillStyle = "rgba(22,35,23,.28)";
    ctx.beginPath();
    ctx.ellipse(x, y + 12, 12, 6, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#354a9a";
    ctx.fillRect(x - 8, y - 16 - hop, 16, 23);
    ctx.fillStyle = "#efbd8a";
    ctx.fillRect(x - 7, y - 30 - hop, 14, 14);
    ctx.fillStyle = "#58402e";
    ctx.fillRect(x - 8, y - 32 - hop, 16, 5);
    ctx.fillStyle = "#273b79";
    ctx.fillRect(x - 7, y + 7 - hop, 6, 9);
    ctx.fillRect(x + 1, y + 7 - hop, 6, 9);
    ctx.fillStyle = "#fff";
    ctx.fillRect(x + 2, y - 24 - hop, 2, 2);
}

function drawWorld() {
    const sky = ctx.createLinearGradient(0, 0, 0, canvas.height);
    sky.addColorStop(0, "#8bc8e3");
    sky.addColorStop(0.58, "#c7e4c5");
    sky.addColorStop(1, "#9dbc71");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const daylight = (Math.sin(worldTime / 16000) + 1) / 2;
    for (let depth = 0; depth < size * 2 - 1; depth += 1) {
        for (let x = Math.max(0, depth - size + 1); x <= Math.min(size - 1, depth); x += 1) {
            const z = depth - x;
            for (let y = 0; y < world[x][z].length; y += 1) drawBlock(x, z, y, world[x][z][y]);
            if (x === player.x && z === player.z) drawPlayer();
        }
    }

    const darkness = 0.38 * (1 - daylight);
    if (darkness > 0.02) {
        ctx.fillStyle = `rgba(15, 24, 49, ${darkness})`;
        ctx.fillRect(0, 0, canvas.width, canvas.height);
    }

    ctx.fillStyle = `rgba(255,255,255,${daylight * 0.8})`;
    ctx.beginPath();
    ctx.arc(canvas.width - 80, 65, 20, 0, Math.PI * 2);
    ctx.fill();
}

function drawMap() {
    const cell = map.width / size;
    for (let x = 0; x < size; x += 1) {
        for (let z = 0; z < size; z += 1) {
            const column = world[x][z];
            const type = column[column.length - 1];
            mapCtx.fillStyle = type === "leaves" ? "#4a8645" : type === "stone" ? "#838a82" : type === "water" ? "#5aaac1" : "#6f9e53";
            mapCtx.fillRect(x * cell, z * cell, cell + 1, cell + 1);
        }
    }
    mapCtx.fillStyle = "#ffe66d";
    mapCtx.strokeStyle = "white";
    mapCtx.beginPath();
    mapCtx.arc((player.x + 0.5) * cell, (player.z + 0.5) * cell, cell * 0.65, 0, Math.PI * 2);
    mapCtx.fill();
    mapCtx.stroke();
    mapDirty = false;
}

function updateTarget(event) {
    const rect = canvas.getBoundingClientRect();
    const mx = (event.clientX - rect.left) * canvas.width / rect.width;
    const my = (event.clientY - rect.top) * canvas.height / rect.height;
    let bestDepth = -1;
    target = null;

    for (let x = 0; x < size; x += 1) {
        for (let z = 0; z < size; z += 1) {
            const [sx, sy] = project(x, z, world[x][z].length);
            const hit = Math.abs((mx - sx) / (tileW / 2)) + Math.abs((my - sy - tileH / 2) / (tileH / 2)) <= 1;
            const depth = x + z + world[x][z].length * 0.01;
            if (hit && depth >= bestDepth) {
                bestDepth = depth;
                target = { x, z };
            }
        }
    }
}

function showToast(text) {
    const toast = document.getElementById("toast");
    toast.textContent = text;
    toast.classList.add("show");
    toastTimer = 1.7;
}

function renderInventory() {
    Object.keys(inventory).forEach((type) => {
        const count = document.getElementById(`count-${type}`);
        if (count && count.textContent !== String(inventory[type])) count.textContent = inventory[type];
    });
    const total = `${Object.values(inventory).reduce((a, b) => a + b, 0)} BLOK`;
    const totalDisplay = document.getElementById("inventory-total");
    if (totalDisplay.textContent !== total) totalDisplay.textContent = total;
    const energyWidth = `${Math.round(player.energy)}%`;
    const energyBar = document.getElementById("energy-bar");
    if (energyBar.style.width !== energyWidth) energyBar.style.width = energyWidth;
    document.querySelectorAll(".slot").forEach((slot) => {
        slot.classList.toggle("selected", slot.dataset.block === selected);
    });
}

function move(dx, dz) {
    const x = Math.max(0, Math.min(size - 1, player.x + dx));
    const z = Math.max(0, Math.min(size - 1, player.z + dz));
    if (x === player.x && z === player.z) return;
    if (world[x][z].length > world[player.x][player.z].length + 1) {
        showToast("Bu yüksekliğe çıkamazsın");
        return;
    }
    player.x = x;
    player.z = z;
    player.energy = Math.max(0, player.energy - 0.4);
    mapDirty = true;
    renderInventory();
}

function mine() {
    if (!target) return showToast("Önce bir bloğa nişan al");
    const column = world[target.x][target.z];
    if (column.length <= 1) return showToast("Altındaki temel kırılamaz");
    if (player.energy < 3) return showToast("Enerji az, biraz bekle");
    const type = column.pop();
    inventory[type] = (inventory[type] || 0) + 1;
    player.energy -= 3;
    mapDirty = true;
    renderInventory();
    drawMap();
}

function place() {
    if (!target) return showToast("Önce bir konum seç");
    if (!inventory[selected]) return showToast("Bu bloktan çantanda yok");
    const column = world[target.x][target.z];
    if (column.length >= 9) return showToast("Bu kule daha fazla yükseltilemez");
    column.push(selected);
    inventory[selected] -= 1;
    mapDirty = true;
    renderInventory();
    drawMap();
}

function saveWorld() {
    try {
        localStorage.setItem(saveKey, JSON.stringify({ world, player, inventory, selected, worldTime }));
        document.getElementById("save-state").textContent = "KAYDEDİLDİ";
        showToast("Dünya bu tarayıcıya kaydedildi");
    } catch (error) {
        document.getElementById("save-state").textContent = "KAYIT HATASI";
        showToast("Kayıt yapılamadı: tarayıcı depolaması kapalı");
    }
}

function loadWorld() {
    try {
        const data = JSON.parse(localStorage.getItem(saveKey) || "null");
        if (!data || !Array.isArray(data.world) || data.world.length !== size) return false;
        if (!data.world.every((column) => Array.isArray(column) && column.length === size)) return false;
        world = data.world;
        Object.assign(player, data.player);
        Object.assign(inventory, data.inventory);
        selected = slotTypes.includes(data.selected) ? data.selected : "grass";
        worldTime = Number(data.worldTime) || 0;
        mapDirty = true;
        return true;
    } catch (error) {
        showToast("Kayıt açılamadı, yeni dünya oluşturuldu");
        return false;
    }
}

function craft(input, amount, output, result) {
    if (inventory[input] < amount) return showToast(`Üretmek için ${amount} ${input} gerekli`);
    inventory[input] -= amount;
    inventory[output] += result;
    renderInventory();
    showToast(`${result} ${output} üretildi`);
}

function frame(time) {
    const delta = Math.min((time - lastTime) / 1000 || 0, 0.05);
    lastTime = time;
    worldTime += delta * 1000;
    player.energy = Math.min(100, player.energy + delta * 1.5);
    if (player.jump > 0) player.jump = Math.max(0, player.jump - delta * 1.8);
    if (toastTimer > 0 && (toastTimer -= delta) <= 0) document.getElementById("toast").classList.remove("show");

    uiTimer -= delta;
    if (uiTimer <= 0) {
        const timeLabel = document.getElementById("time-label");
        const timeText = (Math.sin(worldTime / 16000) + 1) / 2 > 0.35 ? "GÜNDÜZ" : "GECE";
        if (timeLabel.textContent !== timeText) timeLabel.textContent = timeText;
        const posX = document.getElementById("pos-x");
        const posZ = document.getElementById("pos-z");
        if (posX.textContent !== String(player.x)) posX.textContent = player.x;
        if (posZ.textContent !== String(player.z)) posZ.textContent = player.z;
        renderInventory();
        if (mapDirty) drawMap();
        uiTimer = 0.15;
    }
    drawWorld();
    requestAnimationFrame(frame);
}

canvas.addEventListener("mousemove", updateTarget);
canvas.addEventListener("mouseleave", () => { target = null; });
canvas.addEventListener("click", (event) => {
    updateTarget(event);
    if (event.button === 0) mine();
});
canvas.addEventListener("contextmenu", (event) => {
    event.preventDefault();
    updateTarget(event);
    place();
});

document.addEventListener("keydown", (event) => {
    const key = event.key.toLowerCase();
    if (["w", "a", "s", "d", "arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(key)) event.preventDefault();
    if (event.repeat) return;
    if (key === "w" || key === "arrowup") move(0, -1);
    if (key === "s" || key === "arrowdown") move(0, 1);
    if (key === "a" || key === "arrowleft") move(-1, 0);
    if (key === "d" || key === "arrowright") move(1, 0);
    if (key === " " && player.jump === 0) player.jump = 1;
    if (/^[1-6]$/.test(key)) selectBlock(slotTypes[Number(key) - 1]);
});

function selectBlock(type) {
    selected = type;
    renderInventory();
}

document.querySelectorAll(".slot").forEach((button) => button.addEventListener("click", () => selectBlock(button.dataset.block)));
document.getElementById("craft-planks").addEventListener("click", () => craft("log", 1, "planks", 4));
document.getElementById("craft-brick").addEventListener("click", () => craft("stone", 3, "brick", 2));
document.getElementById("save-button").addEventListener("click", saveWorld);
document.getElementById("new-world").addEventListener("click", () => {
    if (!window.confirm("Yeni dünya oluşturulsun mu? Kaydedilmemiş ilerlemen silinir.")) return;
    newWorld();
    document.getElementById("save-state").textContent = "DÜNYA HAZIR";
});

if (!loadWorld()) newWorld();
renderInventory();
requestAnimationFrame(frame);
