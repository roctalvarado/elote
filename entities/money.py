class Money:
    def __init__(self, mxn):
        self.mxn = mxn

    def mxn_to_usd(self) -> float:
        m = float(self.mxn)
        USD_value = 18.41
        USD = m * USD_value

        return USD
        