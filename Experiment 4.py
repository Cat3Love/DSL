class TextEditor:
    def __init__(self):
        self.document = ""             # Current state of document
        self.undo_stack = []           # Stack to store undo history
        self.redo_stack = []           # Stack to store redo history

    def make_change(self, new_text):
        # Save current state before making change
        self.undo_stack.append(self.document)
        self.redo_stack.clear()  # Clear redo history
        self.document = new_text
        print("Change made.")
        self.display_document()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.document)
            self.document = self.undo_stack.pop()
            print("Undo performed.")
        else:
            print("Nothing to undo.")
        self.display_document()

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.document)
            self.document = self.redo_stack.pop()
            print("Redo performed.")
        else:
            print("Nothing to redo.")
        self.display_document()

    def display_document(self):
        print("Current Document State:")
        print(self.document)
        print("-" * 30)

# --------------------------
# Example Usage:
editor = TextEditor()

editor.make_change("Once upon a time")
editor.make_change("Once upon a time, there was a king.")
editor.make_change("Once upon a time, there was a king who rulled a vast kingdom")

editor.undo()
editor.undo()

editor.redo()

editor.make_change("New line added.")

editor.undo()