using System;

namespace BinaryConverterApp
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Binary to Decimal Visualizer ===");
            
            while (true)
            {
                Console.Write("\nEnter a binary number (e.g., 1011) or type 'exit' to quit: ");
                string? input = Console.ReadLine();

                if (input != null && input.ToLower() == "exit")
                {
                    break;
                }

                if (IsValidBinary(input))
                {
                    // Using Math.Pow to manually calculate and explain the math
                    int decimalValue = ConvertBinaryToDecimal(input!);
                    Console.WriteLine($"-> The binary number {input} converts to decimal: {decimalValue}");
                }
                else
                {
                    Console.WriteLine("Error: Please enter a valid binary number containing only 0s and 1s.");
                }
            }
        }

        // Method to validate input
        static bool IsBinary(string input)
        {
            foreach (char c in input)
            {
                if (c != '0' && c != '1') return false;
            }
            return true;
        }

        static bool IsValidBinary(string? input)
        {
            return !string.IsNullOrEmpty(input) && IsBinary(input);
        }

        // Method to calculate binary to decimal
        static int ConvertBinaryToDecimal(string binary)
        {
            int decimalValue = 0;
            int length = binary.Length;

            Console.WriteLine("\nMath Breakdown:");

            for (int i = 0; i < length; i++)
            {
                // Read from right to left
                char bitChar = binary[length - 1 - i];
                int bit = int.Parse(bitChar.ToString());

                // Calculate the positional power of 2
                double positionValue = Math.Pow(2, i);
                int mathResult = bit * (int)positionValue;

                Console.WriteLine($"Bit '{bit}' multiplied by 2^{i} ({positionValue}) = {mathResult}");

                // Add to the running total
                decimalValue += mathResult;
            }

            return decimalValue;
        }
    }
}
