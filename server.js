const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const port = process.env.PORT || 3000;
const dataPath = path.join(__dirname, "hanja", "hanja.json");

const hanjaData = JSON.parse(fs.readFileSync(dataPath, "utf8"));

app.use(express.static(path.join(__dirname, "public")));

app.get("/api/meaning", (req, res) => {
  const char = (req.query.char || "").trim();
  if (!char) {
    return res.status(400).json({ error: "한자를 입력해주세요." });
  }

  const entry = hanjaData[char];
  if (!entry) {
    return res.status(404).json({ error: "해당 한자의 정보가 없습니다." });
  }

  return res.json({
    char,
    meaning: entry.meaning,
    core: entry.core
  });
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
