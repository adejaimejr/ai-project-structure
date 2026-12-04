package factories

import (
	"go.laravel.com/factory"

	"app/models"
)

var Note = factory.New(func(fake *factory.Faker) models.Note {
	return models.Note{Title: fake.Sentence()}
}).For("user", User)

func Titled(title string) func(*factory.Faker, *models.Note) {
	return func(_ *factory.Faker, note *models.Note) {
		note.Title = title
	}
}
