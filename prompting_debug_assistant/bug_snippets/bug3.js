function checkAccess(user) {
    // Bug: uses assignment (=) instead of strict equality (===)
    if (user.role = "admin") {
        return "Access granted: Admin panel";
    } else if (user.role === "editor") {
        return "Access granted: Editor panel";
    } else {
        return "Access denied";
    }
}

const guestUser = { name: "Ali", role: "guest" };
console.log(checkAccess(guestUser));
console.log("User role after check:", guestUser.role);
