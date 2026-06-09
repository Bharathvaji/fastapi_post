package database

import (
	"fmt"
	"log"
	"os"
	"strings"

	"github.com/joho/godotenv"
	"gorm.io/driver/postgres"
	"gorm.io/gorm"
)

var DB *gorm.DB

func ConnectDB() {
	err := godotenv.Load()
	if err != nil {
		err = godotenv.Load("../.env")
	}
	if err != nil {
		log.Println("Warning: .env file not found; using environment variables if available")
	}

	host := os.Getenv("DB_HOST")
	user := os.Getenv("DB_USER")
	password := os.Getenv("DB_PASSWORD")
	dbname := os.Getenv("DB_NAME")
	port := os.Getenv("DB_PORT")

	dsn := fmt.Sprintf("host=%s user=%s password=%s dbname=%s port=%s sslmode=disable",
		host, user, password, dbname, port)

	db, err := gorm.Open(postgres.Open(dsn), &gorm.Config{})
	if err != nil {
		missingDBErr := fmt.Sprintf("database \"%s\" does not exist", dbname)
		if strings.Contains(err.Error(), missingDBErr) {
			adminDSN := fmt.Sprintf("host=%s user=%s password=%s dbname=postgres port=%s sslmode=disable",
				host, user, password, port)
			adminDB, adminErr := gorm.Open(postgres.Open(adminDSN), &gorm.Config{})
			if adminErr != nil {
				log.Fatal("Failed to connect to admin database:", adminErr)
			}

			sqlDB, sqlErr := adminDB.DB()
			if sqlErr != nil {
				log.Fatal("Failed to get admin database handle:", sqlErr)
			}
			defer sqlDB.Close()

			createSQL := fmt.Sprintf("CREATE DATABASE %s", dbname)
			if _, execErr := sqlDB.Exec(createSQL); execErr != nil {
				log.Fatal("Failed to create database:", execErr)
			}

			db, err = gorm.Open(postgres.Open(dsn), &gorm.Config{})
		}
	}

	if err != nil {
		log.Fatal("Failed to connect to database:", err)
	}

	DB = db
	log.Println("Database connected successfully!")
}
