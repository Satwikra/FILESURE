// Draw the waterfront once, independent of the form or the network.
(() => {
  const ctx = document.getElementById("city").getContext("2d");
  ctx.scale(3, 3);
  let seed = 27;
  const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const line = (x, y, a, b) => {
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(a, b);
    ctx.stroke();
  };
  const box = (x, y, w, h, fill) => {
    ctx.fillStyle = fill;
    ctx.fillRect(x, y, w, h);
    ctx.strokeRect(x, y, w, h);
  };
  ctx.lineWidth = 0.65;
  ctx.fillStyle = "#dceafe";
  ctx.beginPath();
  ctx.arc(290, 88, 75, 0, 7);
  ctx.fill();
  for (let k = 0; k < 2; k++) {
    ctx.strokeStyle = k ? "#9ab9e6" : "#c6daf5";
    for (let x = 24; x < 438;) {
      const w = 8 + rand() * 19,
        h =
          12 +
          rand() * Math.min(89, x * 0.49, (465 - x) * 0.68) * (k ? 0.78 : 1);
      box(x, 141 - h, w, h, k ? "#deecff" : "#ebf4ff");
      if (rand() > 0.5) box(x + w / 4, 137 - h, w / 2, 4, "#d5e6fc");
      if (rand() > 0.5) line(x + w / 2, 135 - h, x + w / 2, 128 - h);
      for (let i = x + 3; i < x + w - 1; i += 4) line(i, 144 - h, i, 140);
      for (let j = 146 - h; j < 141; j += 5) line(x, j, x + w, j);
      x += w + rand() * 3;
    }
  }
  ctx.strokeStyle = "#789fd8";
  for (const [x, h, w] of [
    [156, 76, 26],
    [173, 99, 24],
    [340, 106, 24],
    [364, 83, 18],
  ]) {
    box(x + 3, 137 - h, w - 6, 4, "#cfe3ff");
    box(x, 141 - h, w, h, "#ecf5ff");
    for (let i = x + 3; i < x + w; i += 3) line(i, 141 - h, i, 141);
    for (let j = 146 - h; j < 141; j += 6) line(x, j, x + w, j);
    line(x + w * 0.72, 141 - h, x + w * 0.72, 141);
  }
  // Suspended bridge, two pairs of pylons.
  ctx.strokeStyle = "#7ea6dc";
  ctx.lineWidth = 0.7;
  for (const [x, y] of [
    [79, 57],
    [127, 79],
  ]) {
    for (let k = -6; k <= 6; k++) line(x, y + 5, x + k * 7, 128);
    for (const d of [-1, 1]) {
      line(x + d, y, x + d * 6, 140);
      line(x + d * 2, y, x + d * 8, 140);
    }
    line(x - 4, 94, x + 4, 94);
  }
  box(3, 127, 201, 3, "#d4e6fd");
  for (let x = 14; x < 173; x += 22) box(x, 130, 2, 11, "#cee2ff");
  ctx.strokeStyle = "#5485cb";
  ctx.lineWidth = 1;
  const arch = (x, y, w, h, fill) => {
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x, y - h + w * 0.6);
    ctx.quadraticCurveTo(x, y - h + 3, x + w * 0.5, y - h);
    ctx.quadraticCurveTo(x + w, y - h + 3, x + w, y - h + w * 0.6);
    ctx.lineTo(x + w, y);
    ctx.closePath();
    ctx.fillStyle = fill;
    ctx.fill();
    ctx.stroke();
  };
  // Gateway of India
  const pale = "#eaf4ff",
    mid = "#c9e0ff",
    shade = "#99bfef";
  box(206, 73, 117, 70, pale);
  box(234, 57, 61, 86, pale);
  for (const x of [206, 295]) {
    box(x, 78, 28, 9, mid);
    box(x, 90, 28, 49, pale);
    for (let i = x + 2; i < x + 26; i += 5) arch(i, 86, 3, 6, shade);
    arch(x + 6, 141, 16, 32, mid);
    arch(x + 9, 141, 10, 26, shade);
  }
  arch(241, 143, 47, 66, mid);
  arch(245, 143, 39, 61, pale);
  arch(249, 143, 31, 56, "#aacbf4");
  box(233, 67, 63, 7, mid);
  for (let i = 237; i < 295; i += 4) line(i, 68, i, 72);
  box(231, 56, 67, 4, mid);
  for (let i = 234; i < 296; i += 5) box(i, 52, 3, 4, pale);
  for (const x of [204, 232, 290, 317]) {
    const y = x === 204 || x === 317 ? 65 : 47;
    box(x, y, 9, 143 - y, pale);
    box(x - 1, y + 14, 11, 4, mid);
    box(x - 2, y - 3, 13, 4, mid);
    arch(x, y - 3, 9, 10, mid);
    line(x + 4.5, y - 13, x + 4.5, y - 18);
    arch(x + 2, y + 13, 5, 11, shade);
    line(x + 3, y + 22, x + 3, 139);
    line(x + 6, y + 22, x + 6, 139);
    box(x - 1, 134, 11, 9, mid);
  }
  box(198, 141, 134, 4, mid);
  box(193, 145, 144, 3, pale);
  ctx.lineWidth = 0.8;
  ctx.strokeStyle = "#8fb4e7";
  for (let n = 0; n < 90; n++) {
    let x = rand() * 430;
    let y = 146 + rand() * 16;
    line(x, y, x + rand() * 32, y);
  }
  ctx.strokeStyle = "#547fbe";
  ctx.lineWidth = 1.2;
  for (const [x, y, s] of [
    [112, 39, 6],
    [130, 31, 4],
    [147, 51, 4],
    [375, 26, 5],
    [391, 37, 3],
  ]) {
    ctx.beginPath();
    ctx.moveTo(x - s, y);
    ctx.quadraticCurveTo(x - 1, y, x, y + s / 2);
    ctx.quadraticCurveTo(x + 2, y - 1, x + s, y - 1);
    ctx.stroke();
  }
})();
