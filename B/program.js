const player = document.getElementById("player");
const keys = new Set();
const speed = 5;

window.addEventListener("keydown", (event) => {
    const key = event.key.toLowerCase();
    if (["w", "a", "s", "d"].includes(key)) {
        keys.add(key);
        event.preventDefault();
    }
});

window.addEventListener("keyup", (event) => {
    keys.delete(event.key.toLowerCase());
});

function movePlayer() {
    let left = player.offsetLeft;
    let top = player.offsetTop;

    if (keys.has("a")) left -= speed;
    if (keys.has("d")) left += speed;
    if (keys.has("w")) top -= speed;
    if (keys.has("s")) top += speed;

    left = Math.max(0, Math.min(left, window.innerWidth - player.offsetWidth));
    top = Math.max(0, Math.min(top, window.innerHeight - player.offsetHeight));

    player.style.left = `${left}px`;
    player.style.top = `${top}px`;

    requestAnimationFrame(movePlayer);
}

requestAnimationFrame(movePlayer);