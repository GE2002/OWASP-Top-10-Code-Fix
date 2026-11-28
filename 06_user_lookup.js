app.get("/user", async (req, res, next) => {
    const input = req.query.username;

    if (typeof input !== "string") {
        return res.status(400).json({ error: "Enter one username. "});
    }

    const username = input.trim();

    if (!/^[a-zA-Z0-9_]{1,32}$/.test(username)){
        return res.status(400).json({ error: "Invalid username."});
    }

    try {
        const user = await db.collection("users").findOne(
            { username: { $eq: username } },
            { projection: { _id: 0, username: 1 } }
        );

        if (!user) {
            return res.status(404).json({ error: "User not found."});      
        }

        return res.json(user);
    } catch (error) {
        return next(error);
    }
});