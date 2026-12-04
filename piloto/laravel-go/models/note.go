package models

import (
	"context"
	"time"

	"go.laravel.com/auth"
)

type Note struct {
	ID        int64     `json:"id"`
	UserID    int64     `json:"user_id"`
	Title     string    `json:"title"`
	CreatedAt time.Time `json:"created_at"`
	UpdatedAt time.Time `json:"updated_at"`

	User *User `json:"user,omitzero" model:"belongs_to"`
}

func ViewNote(note *Note) auth.Ability[User] {
	return func(_ context.Context, user *User) error {
		if user.ID != note.UserID {
			return auth.DenyAsNotFound()
		}

		return nil
	}
}
