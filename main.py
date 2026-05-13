class Movie:
    def __init__(self, title, duration):
        self.title = title
        self.__duration = duration

    def get_duration(self):
        return self.__duration

    def set_duration(self, new_duration):
        self.__duration = new_duration


m1 = Movie('Avatar', 180)

print(m1.title)
print(m1.get_duration())

m1.set_duration(200)

print(m1.get_duration())
