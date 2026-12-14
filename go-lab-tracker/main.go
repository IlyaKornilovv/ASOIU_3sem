package main

import (
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"
	"text/tabwriter"
)

const usage = `Трекер лабораторных работ

Команды:
  add "Предмет" "Название работы"   добавить работу
  list                              показать все работы
  done ID                           отметить работу сданной
  help                              показать справку

По умолчанию данные сохраняются в labs.json в текущей папке.
Чтобы выбрать другой файл, укажите -file ПУТЬ перед командой.`

func main() {
	if err := run(os.Args[1:], os.Stdout, os.Stderr); err != nil {
		fmt.Fprintln(os.Stderr, "Ошибка:", err)
		os.Exit(1)
	}
}

// run разбирает команду. Вывод передаётся явно, чтобы логика команды
// могла работать как с консолью, так и с другим получателем текста.
func run(args []string, out, errOut io.Writer) error {
	flags := flag.NewFlagSet("labtracker", flag.ContinueOnError)
	flags.SetOutput(errOut)
	path := flags.String("file", "labs.json", "путь к файлу данных")
	flags.Usage = func() { fmt.Fprintln(errOut, usage) }
	if err := flags.Parse(args); err != nil {
		if errors.Is(err, flag.ErrHelp) {
			return nil
		}
		return err
	}

	args = flags.Args()
	if len(args) == 0 || (len(args) == 1 && args[0] == "help") {
		fmt.Fprintln(out, usage)
		return nil
	}

	// Команда сначала проверяет аргументы, затем читает данные.
	// Изменение подтверждается только после успешной записи на диск.
	switch args[0] {
	case "add":
		if len(args) != 3 {
			return errors.New(`использование: add "Предмет" "Название работы"`)
		}
		subject, title := strings.TrimSpace(args[1]), strings.TrimSpace(args[2])
		if subject == "" || title == "" || strings.ContainsAny(subject+title, "\t\r\n") {
			return errors.New("предмет и название должны быть непустыми строками без табуляции и переноса")
		}
		tracker, err := loadTracker(*path)
		if err != nil {
			return err
		}
		lab := tracker.add(subject, title)
		if err := tracker.save(*path); err != nil {
			return err
		}
		fmt.Fprintf(out, "Добавлена работа №%d: %s (%s).\n", lab.ID, lab.Title, lab.Subject)
	case "list":
		if len(args) != 1 {
			return errors.New("команда list не принимает аргументы")
		}
		tracker, err := loadTracker(*path)
		if err != nil {
			return err
		}
		return printLabs(out, tracker.Labs)
	case "done":
		if len(args) != 2 {
			return errors.New("использование: done ID")
		}
		id, err := strconv.Atoi(args[1])
		if err != nil || id < 1 {
			return errors.New("ID должен быть положительным целым числом")
		}
		tracker, err := loadTracker(*path)
		if err != nil {
			return err
		}
		changed, err := tracker.markDone(id)
		if err != nil {
			return err
		}
		if !changed {
			fmt.Fprintf(out, "Работа №%d уже отмечена как сданная.\n", id)
			return nil
		}
		if err := tracker.save(*path); err != nil {
			return err
		}
		fmt.Fprintf(out, "Работа №%d отмечена как сданная.\n", id)
	default:
		return fmt.Errorf("неизвестная команда %q, список команд доступен через help", args[0])
	}
	return nil
}

// tabwriter выравнивает колонки по табуляции, поэтому длина названия
// предмета не влияет на отступы соседних строк.
func printLabs(out io.Writer, labs []Lab) error {
	if len(labs) == 0 {
		_, err := fmt.Fprintln(out, "Список пуст. Добавьте работу командой add.")
		return err
	}
	table := tabwriter.NewWriter(out, 0, 0, 3, ' ', 0)
	fmt.Fprintln(table, "ID\tПредмет\tРабота\tСтатус")
	for _, lab := range labs {
		status := "Не сдана"
		if lab.Done {
			status = "Сдана"
		}
		fmt.Fprintf(table, "%d\t%s\t%s\t%s\n", lab.ID, lab.Subject, lab.Title, status)
	}
	return table.Flush()
}
