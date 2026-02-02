const express = require('express')
const app = express();
const port = 3000;
const cors = require("cors");
const fs = require("fs");

const PAIRINGPATH = "C:/....photos.json";
const STATICPATH = "C:/where are my photos";

const photoToCompare = JSON.parse(fs.readFileSync(PAIRINGPATH));



app.use(cors())
app.use(express.json())


app.get('/latest', (req, res) => {
    // get first key in mapp
    const a = Object.keys(photoToCompare)[0]
    res.json({a: photoToCompare[a].map((s) => s.replace(STATICPATH, "")), b: a });
})

app.post("/submit", (req, res) => {
    const { remove, hashkey } = req.body;
    for (const fn of remove) {
        try {
            fs.renameSync(`${STATICPATH}${fn}`, `${STATICPATH}${fn}_dupe`);
        } catch (e) {
            console.error("Probably already covered elsewhere...")
        }
    }
    // if (remove.length === 0) {
    //     return res.status(200).send();
    // }
    delete photoToCompare[hashkey];
    fs.writeFileSync(PAIRINGPATH, JSON.stringify(photoToCompare))
    res.status(200).send();
    console.log(`Remaining ${Object.keys(photoToCompare).length}`);
})

app.use(express.static(STATICPATH));

app.listen(port, () => {
  console.log(`Example app listening on port ${port}`)
})
      