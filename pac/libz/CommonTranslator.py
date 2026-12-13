
class BitByteTl():
    def BitToList(byte:int, ByteSize:int):
        Bstr = f"{byte:0{ByteSize}b}"
        Blist = []
        for bit in Bstr:
            Blist.append(bit)

        return Blist

class Base62:
    # Source - https://stackoverflow.com/a/1119769
    # Posted by Baishampayan Ghose, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-13, License - CC BY-SA 4.0

    b62 = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encode(num):
        """Encode a positive number into Base X and return the string.

        Arguments:
        - `num`: The number to encode
        """
        if num == 0:
            return Base62.b62[0]
        arr = []
        arr_append = arr.append  # Extract bound-method for faster access.
        _divmod = divmod  # Access to locals is faster.
        base = len(Base62.b62)
        while num:
            num, rem = _divmod(num, base)
            arr_append(Base62.b62[rem])
        arr.reverse()
        return ''.join(arr)

    def decode(string):
        """Decode a Base X encoded string into the number

        Arguments:
        - `string`: The encoded string
        """
        base = len(Base62.b62)
        strlen = len(string)
        num = 0

        idx = 0
        for char in string:
            power = (strlen - (idx + 1))
            num += Base62.b62.index(char) * (base ** power)
            idx += 1

        return num
