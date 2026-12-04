package feature_test

import (
	"strconv"
	"strings"
	"testing"

	"go.laravel.com/db"

	"app/database/factories"
	"app/tests"
)

func TestUsersCanCreateANote(t *testing.T) {
	client := tests.New(t)
	user := client.Create(factories.User)

	client.ActingAs(&user).
		PostJSON("/notes", map[string]any{"title": "Buy milk"}).
		AssertCreated().
		AssertJSON(map[string]any{"title": "Buy milk", "user_id": user.ID})

	client.AssertDatabaseHas("notes", db.Values{"user_id": user.ID, "title": "Buy milk"})
}

func TestANoteNeedsATitleOfAtMost100Characters(t *testing.T) {
	client := tests.New(t)
	user := client.Create(factories.User)

	client.ActingAs(&user).PostJSON("/notes", map[string]any{"title": ""}).AssertUnprocessable()
	client.ActingAs(&user).PostJSON("/notes", map[string]any{"title": strings.Repeat("a", 101)}).AssertUnprocessable()

	client.AssertDatabaseCount("notes", 0)
}

func TestUsersListOnlyTheirOwnNotes(t *testing.T) {
	client := tests.New(t)
	user := client.Create(factories.User)
	other := client.Create(factories.User)
	client.CreateMany(2, factories.Note.For("user", user))
	client.Create(factories.Note.For("user", other))

	client.ActingAs(&user).GetJSON("/notes").AssertOK().AssertJSONCount("", 2)
}

func TestUsersCannotViewAnotherUsersNote(t *testing.T) {
	client := tests.New(t)
	owner := client.Create(factories.User)
	intruder := client.Create(factories.User)
	note := client.Create(factories.Note.For("user", owner))

	client.ActingAs(&owner).GetJSON("/notes/" + itoa(note.ID)).AssertOK()
	client.ActingAs(&intruder).GetJSON("/notes/" + itoa(note.ID)).AssertForbidden()
}

func TestGuestsCannotAccessNotes(t *testing.T) {
	client := tests.New(t)
	note := client.Create(factories.Note)

	client.GetJSON("/notes").AssertUnauthorized()
	client.PostJSON("/notes", map[string]any{"title": "x"}).AssertUnauthorized()
	client.GetJSON("/notes/" + itoa(note.ID)).AssertUnauthorized()
}
func itoa(id int64) string { return strconv.FormatInt(id, 10) }
