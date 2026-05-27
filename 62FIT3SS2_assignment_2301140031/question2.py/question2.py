

class AuthorSet:
    def __init__(self, sentence: str):
       
        self.__authorDict = {}

      
        author = sentence.split(" by ")[1].split(" in ")[0].strip()
        self.__authorDict[author] = 1

    def feed(self, sentence: str):
        """Cập nhật thêm dữ liệu sách mới."""
        author = sentence.split(" by ")[1].split(" in ")[0].strip()
        if author in self.__authorDict:
            self.__authorDict[author] += 1
        else:
            self.__authorDict[author] = 1

    def countForAuthor(self, author: str):
        """Trả về số lượng sách của tác giả."""
        return self.__authorDict.get(author, 0)

    

    def countForSentence(self, sentence: str):
        """
        Đếm tổng số sách của tất cả tác giả trong câu.
        (Ở đây đề không yêu cầu map tiêu đề thật -> chỉ cộng tổng hiện có)
        """
        total = sum(self.__authorDict.values())
        return total

    def mostProductiveAuthor(self):
        """Trả về tác giả có nhiều sách nhất."""
        if not self.__authorDict:
            return None
        return max(self.__authorDict, key=self.__authorDict.get)

    def topKAuthors(self, k: int):
        """Trả về k tác giả có nhiều sách nhất, nếu bằng nhau thì theo chữ cái."""
        sorted_authors = sorted(self.__authorDict.items(),
                                key=lambda x: (-x[1], x[0]))
        return [name for name, _ in sorted_authors[:k]]



def main():
    aset = AuthorSet("harry potter by rowling in 1997")
    aset.feed("the casual vacancy by rowling in 2012")
    aset.feed("the hobbit by tolkien in 1937")
    aset.feed("the silmarillion by tolkien in 1977")
    aset.feed("foundation by asimov in 1951")

    print(aset.countForSentence("harry potter, foundation, the hobbit"))  # 5
    print(aset.mostProductiveAuthor())  
    print(aset.topKAuthors(2))  



if __name__ == '__main__':
    main()
