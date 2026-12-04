package notes

import (
	"net/http"

	"go.laravel.com/auth"
	"go.laravel.com/model"
	"go.laravel.com/validation"
	"go.laravel.com/validation/rule"
	"go.laravel.com/web"

	"app/models"
)

type NewNote struct {
	Title string `json:"title"`
}

func (f *NewNote) Rules() validation.Rules {
	return validation.For(f,
		rule.Field(&f.Title, rule.Required, rule.Max(100)),
	)
}

func Index(r *web.Request) *web.Response {
	notes, err := model.Query[models.Note]().
		WhereEq("user_id", models.CurrentUser(r).ID).
		Latest("id").
		Get(r)
	if err != nil {
		return web.Fail(err)
	}

	return web.JSON(notes)
}

func Store(r *web.Request) *web.Response {
	form, err := r.Validate[NewNote]()
	if err != nil {
		return web.Fail(err)
	}

	note := models.Note{UserID: models.CurrentUser(r).ID, Title: form.Title}
	if err := model.Create(r, &note); err != nil {
		return web.Fail(err)
	}

	return web.JSON(note).WithStatus(http.StatusCreated)
}

func Show(r *web.Request) *web.Response {
	note, err := model.FromRoute[models.Note](r, "note")
	if err != nil {
		return web.Fail(err)
	}

	if err := auth.Authorize(r, models.ViewNote(&note)); err != nil {
		return web.Fail(err)
	}

	return web.JSON(note)
}
