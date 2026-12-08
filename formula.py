# @Author: Ibrahim Bashir
# @Date: 8 December 2026
# @Version: 1.0.0
# This Script turns a line of text like "p -> q" into a structure the computer can evaluate.

# Longest formula we accept. Stops absurd input.
MAX_LENGTH = 200


def tokenize(text):
    # Split text into small pieces (tokens): names, brackets and operators.
    if len(text) > MAX_LENGTH:
        raise ValueError(f"That formula is longer than {MAX_LENGTH} characters.")

    tokens = []
    position = 0
    while position < len(text):
        character = text[position]

        if character.isspace():
            # Spaces carry no meaning, so skip them.
            position += 1
        elif text.startswith("->", position):
            tokens.append("->")
            position += 2
        elif character in "()~&|":
            tokens.append(character)
            position += 1
        elif character.isalpha():
            # A variable name is a letter followed by more letters or digits.
            start = position
            while position < len(text) and text[position].isalnum():
                position += 1
            tokens.append(text[start:position])
        else:
            raise ValueError(
                f"I did not understand the character '{character}' "
                f"at position {position + 1}. Use letters, ( ) ~ & | and ->."
            )
    return tokens

class Parser:
    """Reads tokens and builds a tree.

    The tree uses plain tuples:
      ("var", "p")          a variable
      ("not", tree)         ~tree
      ("and", left, right)  left & right
      ("or", left, right)   left | right
      ("imp", left, right)  left -> right
    """

    def __init__(self, tokens):
        self.tokens = tokens
        self.index = 0

    def peek(self):
        # Look at the next token without using it up.
        if self.index < len(self.tokens):
            return self.tokens[self.index]
        return None

    def take(self):
        # Return the next token and move on.
        token = self.peek()
        self.index += 1
        return token

    def parse(self):
        # Read a whole formula and make sure nothing is left over.
        if not self.tokens:
            raise ValueError("The formula is empty.")
        tree = self.parse_implication()
        if self.peek() is not None:
            raise ValueError(f"Unexpected '{self.peek()}' in the formula.")
        return tree

    def parse_implication(self):
        # "->" binds loosest, so it is read first.
        left = self.parse_or()
        if self.peek() == "->":
            self.take()
            right = self.parse_implication()
            return ("imp", left, right)
        return left

    def parse_or(self):
        left = self.parse_and()
        while self.peek() == "|":
            self.take()
            left = ("or", left, self.parse_and())
        return left

    def parse_and(self):
        left = self.parse_not()
        while self.peek() == "&":
            self.take()
            left = ("and", left, self.parse_not())
        return left

    def parse_not(self):
        if self.peek() == "~":
            self.take()
            return ("not", self.parse_not())
        return self.parse_atom()

    def parse_atom(self):
        token = self.take()
        if token is None:
            raise ValueError("The formula ends too early.")
        if token == "(":
            tree = self.parse_implication()
            if self.take() != ")":
                raise ValueError("A bracket '(' is never closed.")
            return tree
        if token[0].isalpha():
            return ("var", token)
        raise ValueError(f"Unexpected '{token}' in the formula.")


def parse(text):
    # Turn text into a tree.
    return Parser(tokenize(text)).parse()

def variables_in(tree):
    # Return the set of variable names used in a tree.
    kind = tree[0]
    if kind == "var":
        return {tree[1]}
    found = set()
    for part in tree[1:]:
        found |= variables_in(part)
    return found


def evaluate(tree, values):
    # Work out True or False for a tree, given a dict like {"p": True}.
    kind = tree[0]
    if kind == "var":
        return values[tree[1]]
    if kind == "not":
        return not evaluate(tree[1], values)
    left = evaluate(tree[1], values)
    right = evaluate(tree[2], values)
    if kind == "and":
        return left and right
    if kind == "or":
        return left or right
    # Implication is only false when the left is true and the right is false.
    return (not left) or right