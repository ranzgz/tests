const express = require("express");

const app = express();
const PORT = 3000;

app.use(express.json());

let users = [
    { id: 1, name: "Rafka", age: 17 },
    { id: 2, name: "Bifa", age: 17 }
];

// GET - Mengambil semua user
app.get("/api/users", (req, res) => {
    res.json({
        success: true,
        data: users
    });
});

// GET - Mengambil user berdasarkan ID
app.get("/api/users/:id", (req, res) => {
    const user = users.find(u => u.id === Number(req.params.id));

    if (!user) {
        return res.status(404).json({
            success: false,
            message: "User tidak ditemukan"
        });
    }

    res.json(user);
});

// POST - Menambahkan user
app.post("/api/users", (req, res) => {
    const { name, age } = req.body;

    const newUser = {
        id: users.length + 1,
        name,
        age
    };

    users.push(newUser);

    res.status(201).json({
        success: true,
        data: newUser
    });
});

app.listen(PORT, () => {
    console.log(`Server berjalan di http://localhost:${PORT}`);
});