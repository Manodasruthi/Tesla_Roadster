const path = require('path');
const express = require('express');

const app = express();
const PORT = Number(process.env.PORT) || 3000;
const HOST = '0.0.0.0';
const DIST_DIR = path.join(
  __dirname,
  'Roadster_Open_World_Unity_Bundle',
  'Roadster_Open_World_Game',
  'dist'
);

app.use(express.static(DIST_DIR));

app.get('*', (req, res) => {
  res.sendFile(path.join(DIST_DIR, 'index.html'));
});

app.listen(PORT, HOST, () => {
  console.log(`Roadster Open World running at http://${HOST}:${PORT}`);
});
