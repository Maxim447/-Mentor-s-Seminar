package main

import "fmt"

func main() {
	var a, b float64
	var op string

	fmt.Print("Введите первое число: ")
	if _, err := fmt.Scan(&a); err != nil {
		fmt.Println("Ошибка: нужно ввести число")
		return
	}
	fmt.Print("Введите операцию (+, -, *, /): ")
	fmt.Scan(&op)
	fmt.Print("Введите второе число: ")
	if _, err := fmt.Scan(&b); err != nil {
		fmt.Println("Ошибка: нужно ввести число")
		return
	}

	switch op {
	case "+":
		fmt.Printf("%g + %g = %g\n", a, b, a+b)
	case "-":
		fmt.Printf("%g - %g = %g\n", a, b, a-b)
	case "*":
		fmt.Printf("%g * %g = %g\n", a, b, a*b)
	case "/":
		if b == 0 {
			fmt.Println("Ошибка: деление на ноль")
		} else {
			fmt.Printf("%g / %g = %g\n", a, b, a/b)
		}
	default:
		fmt.Println("Ошибка: неизвестная операция")
	}
}
