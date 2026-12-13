
class BitByteTl():
    def BitToList(byte:int, ByteSize:int):
        Bstr = f"{byte:0{ByteSize}b}"
        Blist = []
        for bit in Bstr:
            Blist.append(bit)

        return Blist