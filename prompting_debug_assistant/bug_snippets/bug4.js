function filterActiveUsers(users) {
    const active = [];
    // Bug: missing closing parenthesis in for loop condition
    for (let i = 0; i < users.length; i++ {
        if (users[i].isActive === true) {
            active.push(users[i].name);
        }
    }
    return active;
}

const sampleUsers = [
    { name: "Nihad", isActive: true },
    { name: "Sara", isActive: false },
    { name: "Murad", isActive: true }
];

console.log(filterActiveUsers(sampleUsers));
