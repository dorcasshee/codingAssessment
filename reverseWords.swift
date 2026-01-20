// Assignment 1: Reverse Each Word in String Input

import Foundation

func reverseWords(_ str: String) -> String {
    /*
        Reverses the order of characters in each word in the input string.
        Preserves the position of non-alphanumeric characters.
    */
    guard !str.isEmpty else { return str }
    
    var validWord: String  = ""
    var result: String = ""
    
    for (idx, char) in str.enumerated() {
        if char.isNumber || char.isLetter {
            validWord.append(char)
            
            if idx == (str.count - 1) {
                result.append(contentsOf: validWord.reversed())
            }
        } else {
            if !validWord.isEmpty {
                result.append(contentsOf: validWord.reversed())
            }
            
            result.append(char)
            validWord = ""
        }
    }
    
    return result
}

func main() {
    let testCases: [String] = [
        "String; 2be reversed...", 
        "", 
        ",,, 1  ,,,", 
        "Hello, world!", 
        "AaAAH! WHY?!1", 
        "\u{2305} ; text", 
        "help pleh",
        "$(&#)",
        "     Telegram    ",
        "12345 678910",
        "<The brown fox jumps over the wall.>",
        "Civic",
        """
        This is a test case with multiple lines.
            Each line should be processed separately.
        Including tabs!12
        """
        ]

    for test in testCases {
        print(reverseWords(test))
    }
}

main()
