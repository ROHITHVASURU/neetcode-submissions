class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = "".join(str(len(string)) + "#" + string for string in strs)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        result = []
        ptr = 0
        while ptr < len(s):
            j = ptr
            while s[j] != "#":
                j += 1
            length = int(s[ptr:j])
            ptr = j + 1
            result.append(s[ptr : ptr+length])
            ptr += length
        return result
