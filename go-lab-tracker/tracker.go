package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"path/filepath"
)

// Lab хранит данные одной работы. Теги задают имена полей в JSON.
type Lab struct {
	ID      int    `json:"id"`
	Subject string `json:"subject"`
	Title   string `json:"title"`
	Done    bool   `json:"done"`
}

type Tracker struct {
	Labs []Lab `json:"labs"`
}

func (t *Tracker) add(subject, title string) Lab {
	// Ищем наибольший ID: идентификатор не зависит от позиции в срезе.
	id := 1
	for _, lab := range t.Labs {
		if lab.ID >= id {
			id = lab.ID + 1
		}
	}
	lab := Lab{ID: id, Subject: subject, Title: title}
	// Булево поле Done получает нулевое значение false.
	t.Labs = append(t.Labs, lab)
	return lab
}

func (t *Tracker) markDone(id int) (bool, error) {
	// Индекс нужен для изменения элемента среза. Переменная цикла
	// в форме “for _, lab := range ...” содержала бы копию структуры.
	for i := range t.Labs {
		if t.Labs[i].ID == id {
			if t.Labs[i].Done {
				return false, nil
			}
			t.Labs[i].Done = true
			return true, nil
		}
	}
	return false, fmt.Errorf("работа №%d не найдена", id)
}

func loadTracker(path string) (*Tracker, error) {
	data, err := os.ReadFile(path)
	if errors.Is(err, os.ErrNotExist) {
		return &Tracker{}, nil
	}
	if err != nil {
		return nil, fmt.Errorf("чтение файла %q: %w", path, err)
	}

	var tracker *Tracker
	if err := json.Unmarshal(data, &tracker); err != nil {
		return nil, fmt.Errorf("чтение JSON из %q: %w", path, err)
	}
	if tracker == nil || tracker.Labs == nil {
		return nil, fmt.Errorf("в файле %q ожидается объект с массивом labs", path)
	}
	return tracker, nil
}

func (t *Tracker) save(path string) error {
	data, err := json.MarshalIndent(t, "", "  ")
	if err != nil {
		return fmt.Errorf("подготовка JSON: %w", err)
	}
	// Пишем во временный файл в той же папке. Замена основного файла
	// происходит только после записи и закрытия временного.
	file, err := os.CreateTemp(filepath.Dir(path), ".labtracker-*")
	if err != nil {
		return fmt.Errorf("подготовка файла %q: %w", path, err)
	}
	defer os.Remove(file.Name())
	_, writeErr := file.Write(append(data, '\n'))
	closeErr := file.Close()
	if err := errors.Join(writeErr, closeErr); err != nil {
		return fmt.Errorf("запись файла %q: %w", path, err)
	}
	if err := os.Rename(file.Name(), path); err != nil {
		return fmt.Errorf("сохранение файла %q: %w", path, err)
	}
	return nil
}
