class Palindrome:
    def __init__(self, phrase):
        self.phrase = phrase

    def is_palindrome(self) -> bool:
        p = self.phrase
        # Si es palíndromo retorna true
        # Si no, retorna false

        clean_phrase = p.replace(' ','').lower()
        reversed_phrase = ''
        for l in clean_phrase:
            reversed_phrase = l + reversed_phrase

        if clean_phrase == reversed_phrase:
            return True
        else:
            return False