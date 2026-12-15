class Twitter:

    def __init__(self):
        # self.feeds = defaultdict(deque) #key: userid, value: feed list (heap)
        self.feeds = [set() for _ in range(501)]
        self.followers = [set() for _ in range(501)]
        #  self.posted = defaultdict(deque)
        self.posted = [set() for _ in range(501)]
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posted[userId].add((tweetId, self.counter))
        # self.feeds.appendleft((tweetId, self.counter))
        self.feeds[userId].add((tweetId, self.counter))
        for follower in self.followers[userId]:
            self.feeds[follower].add((tweetId, self.counter))
        self.counter += 1
        # if len(self.posted[userId]) > 10:
        #     self.posted[userId].popleft()

    def getNewsFeed(self, userId: int) -> List[int]:
        # print(f"feed of user {userId}: {self.feeds[userId]}")
        # print(self.feeds)
        feeds = sorted(list(self.feeds[userId]), key=lambda x: -x[1])[:10]
        return [el[0] for el in feeds]

    def follow(self, followerId: int, followeeId: int) -> None:
        # self.following[followerId].append(followeeId)
        self.followers[followeeId].add(followerId)
        self.feeds[followerId] |= self.posted[followeeId]

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followers[followeeId]:
            self.followers[followeeId].remove(followerId)
        if followeeId != followerId:
            self.feeds[followerId] = self.feeds[followerId] - self.posted[followeeId]
        # self.feeds[followerId] |= set(self.posted[followerId])


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)