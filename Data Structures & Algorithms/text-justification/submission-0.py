class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        rows = []
        curWidth = 0
        row = []
        for w in words:
            if len(row) == 0:
                row.append(w)
                curWidth += len(w)
            elif (curWidth + 1 + len(w)) <= maxWidth:
                row.append(w)
                curWidth += 1 + len(w)
            else:
                rows.append(row)
                row = [w]
                curWidth = len(w)
        rows.append(row)
        res = []

        for i, row in enumerate(rows):
            n = len(row)
            if i == (len(rows)-1):
                res.append(" ".join(row).ljust(maxWidth))
                break
            if n == 1:
                res.append(row[0].ljust(maxWidth))
                continue

            spaceLeft = maxWidth - (sum(len(s) for s in row))
            spacePerWord = spaceLeft // (n-1)
            spaceMore = spaceLeft % (n-1)
            rowWithSpace = []
            for j in range(len(row)):
                rowWithSpace.append(row[j])
                if j < spaceMore:
                    rowWithSpace.append(" " * (spacePerWord + 1))
                elif j == (len(row)-1):
                    break
                else:
                    rowWithSpace.append(" " * spacePerWord)
            res.append("".join(rowWithSpace))
        return res
