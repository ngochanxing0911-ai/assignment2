
class AuthorSet:
    def __init__(self, sentence: str):
        self.__authorDict = {}

        author = sentence.split(" by ")[1].split(" in ")[0].strip()
        self.__authorDict[author] = 1 

    def feed(self, sentence: str):
        """Cập nhật thêm một câu mới (sách mới)."""
        author = sentence.split(" by ")[1].split(" in ")[0].strip()
        if author in self.__authorDict:
            self.__authorDict[author] += 1
        else:
            self.__authorDict[author] = 1

    def countForAuthor(self, author: str):
        """Trả về số lượng sách của tác giả. Nếu không có, trả về 0."""
        return self.__authorDict.get(author, 0)


def main():
    aset = AuthorSet("harry potter by rowling in 1997")
    aset.feed("the casual vacancy by rowling in 2012")
    aset.feed("the hobbit by tolkien in 1937")

    print(aset.countForAuthor("rowling"))  # 2
    print(aset.countForAuthor("tolkien"))  # 1
    print(aset.countForAuthor("asimov"))   # 0


if __name__ == '__main__':
    main()
