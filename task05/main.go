package main

import "fmt"

func main() {
	var n int
	fmt.Print("Введите количество чисел N: ")
	if _, err := fmt.Scan(&n); err != nil || n < 1 {
		fmt.Println("Ошибка: N должно быть целым числом больше 0")
		return
	}

	var maxV, minV int
	for i := 0; i < n; i++ {
		var x int
		fmt.Printf("Число %d: ", i+1)
		if _, err := fmt.Scan(&x); err != nil {
			fmt.Println("Ошибка: нужно ввести целое число")
			return
		}
		if i == 0 || x > maxV {
			maxV = x
		}
		if i == 0 || x < minV {
			minV = x
		}
	}

	fmt.Println("Максимум:", maxV)
	fmt.Println("Минимум:", minV)
}
