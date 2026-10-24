package main

import "fmt"

func main() {
	var n int
	fmt.Print("Введите количество чисел N: ")
	if _, err := fmt.Scan(&n); err != nil || n < 1 {
		fmt.Println("Ошибка: N должно быть целым числом больше 0")
		return
	}

	sum, evens, odds := 0, 0, 0
	var maxV, minV int
	for i := 0; i < n; i++ {
		var x int
		fmt.Printf("Число %d: ", i+1)
		if _, err := fmt.Scan(&x); err != nil {
			fmt.Println("Ошибка: нужно ввести целое число")
			return
		}
		sum += x
		if i == 0 || x > maxV {
			maxV = x
		}
		if i == 0 || x < minV {
			minV = x
		}
		if x%2 == 0 {
			evens++
		} else {
			odds++
		}
	}

	fmt.Println("Сумма:", sum)
	fmt.Printf("Среднее: %.2f\n", float64(sum)/float64(n))
	fmt.Println("Максимум:", maxV)
	fmt.Println("Минимум:", minV)
	fmt.Println("Чётных:", evens)
	fmt.Println("Нечётных:", odds)
}
