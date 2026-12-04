package routes

import (
	laravel "go.laravel.com"
	"go.laravel.com/auth"
	"go.laravel.com/config"
	"go.laravel.com/routing"
	"go.laravel.com/web"

	"app/handlers/notes"
	"app/models"
)

func API(route *routing.Router, cfg *config.Config) {
	route.Get("/version", version)

	route.Middleware(auth.Via(apiUser)).Resource("notes", routing.Resource{
		Index: notes.Index,
		Store: notes.Store,
		Show:  notes.Show,
	})
}

func apiUser(*web.Request) (*models.User, error) {
	return nil, nil
}

func version(*web.Request) *web.Response {
	return web.JSON(map[string]string{"laravel": laravel.Version})
}
