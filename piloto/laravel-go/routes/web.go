package routes

import (
	"net/http"

	"go.laravel.com/auth"
	"go.laravel.com/config"
	"go.laravel.com/routing"
	"go.laravel.com/web"

	"app/handlers/notes"
	"app/handlers/welcome"
)

func Web(route *routing.Router, cfg *config.Config) {
	route.Get("/", welcome.Show)

	notesRoutes := route.Middleware(auth.Authenticate{})
	notesRoutes.Get("/notes", notes.Index)
	notesRoutes.Post("/notes", notes.Store)
	notesRoutes.Get("/notes/{note}", notes.Show)

	route.Fallback(func(*web.Request) *web.Response {
		return web.Abort(http.StatusNotFound)
	})
}
