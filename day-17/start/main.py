class User:
    def __init__(self, user_id, username):
        self.user_id = user_id
        self.username = username
        self.followers = 0
        self.following = 0

    def follow(self, user):
        user.following += 1
        user.followers += 1

user_1 = User("001", "shj")
print(user_1.follow("001"), user_1.username, user_1.followers)