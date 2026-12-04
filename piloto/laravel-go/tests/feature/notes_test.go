package feature_test

import (
	"strconv"
	"testing"

	"app/database/factories"
	"app/tests"
)

func TestUsersCanCreateAValidNote(t *testing.T) {
	client := tests.New(t)
	user := client.Create(factories.User)

	client.ActingAs(&user).
		PostJSON("/api/notes", map[string]string{"title": "Lista de compras"}).
		AssertCreated().
		AssertJSON(map[string]any{
			"user_id": user.ID,
			"title":   "Lista de compras",
		})
}

func TestEmptyTitleFailsValidation(t *testing.T) {
	client := tests.New(t)
	user := client.Create(factories.User)

	client.ActingAs(&user).
		PostJSON("/api/notes", map[string]string{"title": ""}).
		AssertUnprocessable().
		AssertInvalid("title")
}

func TestUsersOnlyListTheirOwnNotes(t *testing.T) {
	client := tests.New(t)
	owner := client.Create(factories.User)
	other := client.Create(factories.User)

	mine := client.Create(factories.Note.For("user", owner).State(factories.Titled("Minha")))
	client.Create(factories.Note.For("user", other).State(factories.Titled("Alheia")))

	client.ActingAs(&owner).
		GetJSON("/api/notes").
		AssertOK().
		AssertJSONCount("", 1).
		AssertJSON([]any{
			map[string]any{"id": mine.ID, "title": "Minha"},
		})
}

func TestUsersCannotViewAnotherUsersNote(t *testing.T) {
	client := tests.New(t)
	owner := client.Create(factories.User)
	other := client.Create(factories.User)
	note := client.Create(factories.Note.For("user", owner))
	path := "/api/notes/" + strconv.FormatInt(note.ID, 10)

	client.ActingAs(&other).GetJSON(path).AssertNotFound()
	client.ActingAs(&owner).GetJSON(path).AssertOK().AssertJSON(map[string]any{"id": note.ID})
}

func TestGuestsCannotAccessNotes(t *testing.T) {
	client := tests.New(t)
	owner := client.Create(factories.User)
	note := client.Create(factories.Note.For("user", owner))
	path := "/api/notes/" + strconv.FormatInt(note.ID, 10)

	client.GetJSON("/api/notes").AssertUnauthorized()
	client.PostJSON("/api/notes", map[string]string{"title": "Segredo"}).AssertUnauthorized()
	client.GetJSON(path).AssertUnauthorized()
}
