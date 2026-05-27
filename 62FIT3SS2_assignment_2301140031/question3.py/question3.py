
import json

class AuthorSet:
    def __init__(self, sentence: str):
        self.__authorDict = {}
        author = sentence.split(" by ")[1].split(" in ")[0].strip()
        self.__authorDict[author] = 1

    def feed(self, sentence: str):
        author = sentence.split(" by ")[1].split(" in ")[0].strip()
        if author in self.__authorDict:
            self.__authorDict[author] += 1
        else:
            self.__authorDict[author] = 1

    def countForAuthor(self, author: str):
        return self.__authorDict.get(author, 0)

    def countForSentence(self, sentence: str):
        total = sum(self.__authorDict.values())
        return total

    def mostProductiveAuthor(self):
        if not self.__authorDict:
            return None
        return max(self.__authorDict, key=self.__authorDict.get)

    def topKAuthors(self, k: int):
        sorted_authors = sorted(self.__authorDict.items(),
                                key=lambda x: (-x[1], x[0]))
        return [name for name, _ in sorted_authors[:k]]

    

    def feedFromFile(self, filename: str):
        """Đọc file đầu vào và cập nhật dữ liệu vào authorDict."""
        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:  
                        self.feed(line)
        except FileNotFoundError:
            print(f"⚠️ File '{filename}' không tồn tại.")

    def createJSONFile(self, filename: str):
        """Tạo file JSON đã sắp xếp giảm dần theo số lượng sách."""
        sorted_dict = dict(sorted(self.__authorDict.items(),
                                  key=lambda x: (-x[1], x[0])))

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(sorted_dict, f, indent=2)

        print(f"✅ Đã tạo file JSON: {filename}")



def main():
    aset = AuthorSet("the silmarillion by tolkien in 1977")
    aset.feedFromFile("sample.txt")       
    aset.createJSONFile("sample.json")    

   
    print("Từ điển kết quả:", aset._AuthorSet__authorDict)


if __name__ == '__main__':
    main()
