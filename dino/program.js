'use strict';

const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d');
const scoreDisplay = document.getElementById('score');
const bestDisplay = document.getElementById('best');
const overlay = document.getElementById('overlay');
const overlayKicker = document.getElementById('overlay-kicker');
const overlayTitle = document.getElementById('overlay-title');
const overlayCopy = document.getElementById('overlay-copy');
const startButton = document.getElementById('start-button');
const pauseIndicator = document.getElementById('pause-indicator');

const width = canvas.width;
const height = canvas.height;
const groundY = 276;
const dino = { x: 92, y: groundY - 48, width: 44, height: 48, velocityY: 0, ducking: false };
const gravity = 0.72;
const jumpPower = -13.1;
const obstacles = [];
const clouds = [{ x: 180, y: 82 }, { x: 500, y: 47 }, { x: 825, y: 107 }];
let state = 'ready';
let score = 0;
let best = Number(localStorage.getItem('minik-dino-best') || 0);
let speed = 5.2;
let spawnTimer = 65;
let frame = 0;
let night = false;
let nightTimer = 0;
let animationFrame = 0;

bestDisplay.textContent = formatScore(best);

function formatScore(value) {
	return String(value).padStart(5, '0');
}

function currentScore() {
	return Math.floor(score / 5);
}

function startGame() {
	score = 0;
	speed = 5.2;
	spawnTimer = 65;
	obstacles.length = 0;
	dino.y = groundY - dino.height;
	dino.velocityY = 0;
	dino.ducking = false;
	state = 'running';
	overlay.classList.add('is-hidden');
	pauseIndicator.hidden = true;
	scoreDisplay.textContent = formatScore(score);
}

function jump() {
	if (state !== 'running') return;
	if (dino.y >= groundY - dino.height - 1) {
		dino.velocityY = jumpPower;
		dino.ducking = false;
	}
}

function endGame() {
	state = 'over';
	const finalScore = currentScore();
	if (finalScore > best) {
		best = finalScore;
		localStorage.setItem('minik-dino-best', String(best));
		bestDisplay.textContent = formatScore(best);
		overlayKicker.textContent = 'YENİ REKOR';
		overlayTitle.textContent = 'Harika koştun!';
	} else {
		overlayKicker.textContent = 'KOŞU BİTTİ';
		overlayTitle.textContent = 'Bir tur daha?';
	}
	overlayCopy.textContent = `Skorun ${formatScore(finalScore)}. Bir sonraki rekor senin olabilir.`;
	startButton.innerHTML = '<span aria-hidden="true">↻</span> Yeniden oyna';
	overlay.classList.remove('is-hidden');
}

function togglePause() {
	if (state === 'running') {
		state = 'paused';
		pauseIndicator.hidden = false;
	} else if (state === 'paused') {
		state = 'running';
		pauseIndicator.hidden = true;
	}
}

function handleKeyDown(event) {
	if (['Space', 'ArrowUp', 'ArrowDown'].includes(event.code)) event.preventDefault();
	if (event.code === 'KeyP' || event.code === 'Escape') {
		togglePause();
		return;
	}
	if (state !== 'running') {
		if (['Space', 'ArrowUp', 'Enter'].includes(event.code)) startGame();
		return;
	}
	if (event.code === 'Space' || event.code === 'ArrowUp') jump();
	if (event.code === 'ArrowDown') dino.ducking = true;
}

function handleKeyUp(event) {
	if (event.code === 'ArrowDown') dino.ducking = false;
}

function addObstacle() {
	const isBird = score > 300 && Math.random() > 0.66;
	const size = isBird ? { width: 42, height: 28 } : { width: 25 + Math.floor(Math.random() * 18), height: 39 + Math.floor(Math.random() * 15) };
	obstacles.push({ x: width + 10, y: isBird ? groundY - 72 - Math.random() * 45 : groundY - size.height, ...size, isBird, wing: 0 });
	spawnTimer = 75 + Math.random() * 58 - Math.min(speed * 2, 15);
}

function update() {
	frame += 1;
	clouds.forEach((cloud) => {
		cloud.x -= state === 'running' ? speed * 0.16 : 0.35;
		if (cloud.x < -70) cloud.x = width + 40;
	});
	nightTimer += 1;
	if (nightTimer > 1100) {
		night = !night;
		nightTimer = 0;
	}

	if (state !== 'running') return;
	score += 1;
	speed = Math.min(11.5, 5.2 + score / 1000);
	scoreDisplay.textContent = formatScore(currentScore());
	spawnTimer -= 1;
	if (spawnTimer <= 0) addObstacle();

	const heightNow = dino.ducking && dino.y >= groundY - dino.height - 1 ? 29 : dino.height;
	dino.velocityY += gravity;
	dino.y = Math.min(groundY - heightNow, dino.y + dino.velocityY);
	if (dino.y >= groundY - heightNow) dino.velocityY = 0;

	obstacles.forEach((obstacle) => {
		obstacle.x -= speed;
		obstacle.wing += 0.18;
		const dinoHeight = dino.ducking && dino.y >= groundY - dino.height - 1 ? 29 : dino.height;
		const hit = dino.x + 10 < obstacle.x + obstacle.width - 4 && dino.x + dino.width - 8 > obstacle.x + 4 && dino.y + dinoHeight - 5 > obstacle.y + 4 && dino.y + 7 < obstacle.y + obstacle.height - 3;
		if (hit) endGame();
	});
	while (obstacles.length && obstacles[0].x + obstacles[0].width < 0) obstacles.shift();
}

function drawBackground() {
	ctx.fillStyle = night ? '#243b41' : '#eaf3dc';
	ctx.fillRect(0, 0, width, height);

	ctx.fillStyle = night ? '#f0d47a' : '#e7b64f';
	ctx.beginPath();
	ctx.arc(822, 72, 22, 0, Math.PI * 2);
	ctx.fill();
	if (night) {
		ctx.fillStyle = '#243b41';
		ctx.beginPath();
		ctx.arc(831, 64, 19, 0, Math.PI * 2);
		ctx.fill();
	}

	ctx.fillStyle = night ? '#31545a' : '#d9e8ca';
	clouds.forEach((cloud) => {
		ctx.fillRect(cloud.x, cloud.y, 37, 8);
		ctx.fillRect(cloud.x + 8, cloud.y - 7, 17, 7);
		ctx.fillRect(cloud.x + 28, cloud.y + 3, 14, 5);
	});

	ctx.fillStyle = night ? '#345c57' : '#d2e2c2';
	for (let index = 0; index < 12; index += 1) {
		const x = ((index * 103 - frame * (state === 'running' ? speed * 0.36 : 1)) % (width + 90) + width + 90) % (width + 90) - 45;
		ctx.fillRect(x, groundY - 20, 34, 20);
		ctx.fillRect(x + 7, groundY - 29, 19, 9);
	}

	ctx.fillStyle = night ? '#8bb28b' : '#8b9b73';
	ctx.fillRect(0, groundY, width, 2);
	ctx.fillStyle = night ? '#577963' : '#b4c39a';
	for (let index = 0; index < 28; index += 1) {
		const x = ((index * 47 - frame * (state === 'running' ? speed : 1)) % (width + 30) + width + 30) % (width + 30) - 15;
		ctx.fillRect(x, groundY + 10 + (index % 3) * 7, index % 4 === 0 ? 13 : 7, 2);
	}
}

function drawDino() {
	const isDucking = dino.ducking && dino.y >= groundY - dino.height - 1;
	const x = dino.x;
	const y = isDucking ? groundY - 30 : dino.y;
	const color = night ? '#e5f0d8' : '#27785b';
	ctx.fillStyle = color;
	if (isDucking) {
		ctx.fillRect(x + 2, y + 9, 41, 18);
		ctx.fillRect(x + 26, y, 19, 15);
		ctx.fillRect(x + 39, y + 3, 11, 5);
		ctx.fillRect(x - 5, y + 13, 9, 7);
		ctx.fillRect(x + 9, y + 25, 6, 6);
		ctx.fillRect(x + 31, y + 25, 6, 6);
	} else {
		ctx.fillRect(x + 7, y + 15, 27, 29);
		ctx.fillRect(x + 24, y + 2, 20, 20);
		ctx.fillRect(x + 38, y + 8, 12, 6);
		ctx.fillRect(x, y + 19, 11, 9);
		ctx.fillRect(x + 28, y + 21, 7, 7);
		const runningLeg = Math.floor(frame / 6) % 2 === 0;
		ctx.fillRect(x + 10, y + 40, 7, runningLeg ? 8 : 3);
		ctx.fillRect(x + 26, y + 40, 7, runningLeg ? 3 : 8);
	}
	ctx.fillStyle = night ? '#243b41' : '#eaf3dc';
	ctx.fillRect(x + 37, y + (isDucking ? 5 : 6), 4, 4);
}

function drawCactus(obstacle) {
	ctx.fillStyle = night ? '#d2bd73' : '#426b47';
	if (obstacle.isBird) {
		const wingUp = Math.sin(obstacle.wing) > 0;
		ctx.fillRect(obstacle.x + 4, obstacle.y + 10, 32, 10);
		ctx.fillRect(obstacle.x + 30, obstacle.y + 7, 10, 8);
		ctx.fillRect(obstacle.x, obstacle.y + 11, 8, 5);
		ctx.fillRect(obstacle.x + 15, obstacle.y + (wingUp ? 2 : 18), 13, 5);
		ctx.fillRect(obstacle.x + 5, obstacle.y + 2, 9, 5);
		return;
	}
	ctx.fillRect(obstacle.x + obstacle.width * 0.38, obstacle.y, obstacle.width * 0.3, obstacle.height);
	ctx.fillRect(obstacle.x + 1, obstacle.y + obstacle.height * 0.4, obstacle.width * 0.48, 7);
	ctx.fillRect(obstacle.x + 1, obstacle.y + obstacle.height * 0.28, 7, obstacle.height * 0.2);
	ctx.fillRect(obstacle.x + obstacle.width * 0.57, obstacle.y + obstacle.height * 0.58, obstacle.width * 0.4, 7);
	ctx.fillRect(obstacle.x + obstacle.width * 0.82, obstacle.y + obstacle.height * 0.43, 7, obstacle.height * 0.2);
}

function draw() {
	drawBackground();
	obstacles.forEach(drawCactus);
	drawDino();
	if (state === 'running' && Math.floor(score / 5) > 0 && Math.floor(score / 5) % 100 === 0) {
		ctx.fillStyle = night ? '#dce8ca' : '#87947b';
		ctx.font = '12px Courier New';
		ctx.fillText('+' + formatScore(Math.floor(score / 5)), width - 94, 30);
	}
}

function loop() {
	update();
	draw();
	animationFrame = window.requestAnimationFrame(loop);
}

startButton.addEventListener('click', startGame);
canvas.addEventListener('pointerdown', () => {
	if (state === 'running') jump();
	else startGame();
});
window.addEventListener('keydown', handleKeyDown);
window.addEventListener('keyup', handleKeyUp);
window.addEventListener('blur', () => {
	if (state === 'running') togglePause();
});

draw();
animationFrame = window.requestAnimationFrame(loop);
