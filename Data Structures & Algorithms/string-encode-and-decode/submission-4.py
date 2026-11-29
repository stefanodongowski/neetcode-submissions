class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_list = ""
        for i, s in enumerate(strs):
            if i != 0:
                encoded_list += "%sp;"
            match s:
                case "":
                    encoded_list += "%e;"
                case _:
                    encoded_list += s
        return encoded_list



    def decode(self, s: str) -> List[str]:
        if len(s) == 0: return []
        decoded_list = s.split("%sp;")
        for i, item in enumerate(decoded_list):
            match item:
                case "%e;":
                    decoded_list[i] = ""
        return decoded_list
