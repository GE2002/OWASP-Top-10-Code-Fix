app.get("/profile/:userId", async (req, res, next) => {
    if (!req.user) {
        return res.status(401).json({ error: "please sign in." });
    }

    const user_Id = String(req.user.id);

    if (req.params.userId !== user_Id) {
        return res.status(403).json({ error: "Access denied." });
    }

    try {
        const user = await User.findById(user_Id)
        .select("username")
        .exec()

        if (!user) {
            return res.status(404).json({ error: "Profile not found." });
        }

        return res.json({ username: user.username });
    } catch (error) {
        return next(error);
    }
});