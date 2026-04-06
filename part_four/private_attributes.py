class Myclass:
    def __init__(self, value):
        self._private_attribute = value

    def get_private_attribute(self):
        print("Getting private attribute value:", self._private_attribute)
        return self._private_attribute

    def set_private_attribute(self, value):
        print("Setting private attribute to:", value)
        self._private_attribute = value

    language = property(fget=get_private_attribute, fset=set_private_attribute)


if __name__ == '__main__':
    obj = Myclass("Python")
    obj.language = "Java"
    print(obj.language)
