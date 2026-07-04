-- ============================================================
-- AI Business Intelligence Platform — Database Schema
-- ============================================================
-- PostgreSQL schema for all core tables.
-- Run: psql -U postgres -d ai_bizplatform -f schema.sql
-- ============================================================

-- Enable UUID extension (optional, for future use)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ──────────────────────────────────────────────────────────────
-- Users Table
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS users (
    id              SERIAL PRIMARY KEY,
    email           VARCHAR(255) NOT NULL UNIQUE,
    full_name       VARCHAR(255) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role            VARCHAR(50)  NOT NULL DEFAULT 'user',
    is_active       BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);

-- ──────────────────────────────────────────────────────────────
-- Projects Table
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS projects (
    id          SERIAL PRIMARY KEY,
    user_id     INTEGER      NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name        VARCHAR(255) NOT NULL,
    description TEXT,
    industry    VARCHAR(255),
    status      VARCHAR(50)  NOT NULL DEFAULT 'draft',
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    updated_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_projects_user ON projects(user_id);

-- ──────────────────────────────────────────────────────────────
-- Market Data Table
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS market_data (
    id           SERIAL PRIMARY KEY,
    project_id   INTEGER NOT NULL UNIQUE REFERENCES projects(id) ON DELETE CASCADE,
    trends       JSONB,
    problems     JSONB,
    startup_ideas JSONB,
    sources      JSONB,
    raw_analysis TEXT,
    created_at   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ──────────────────────────────────────────────────────────────
-- Cost Models Table
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS cost_models (
    id                SERIAL PRIMARY KEY,
    project_id        INTEGER NOT NULL UNIQUE REFERENCES projects(id) ON DELETE CASCADE,
    compute_cost      DOUBLE PRECISION DEFAULT 0.0,
    storage_cost      DOUBLE PRECISION DEFAULT 0.0,
    network_cost      DOUBLE PRECISION DEFAULT 0.0,
    total_monthly     DOUBLE PRECISION DEFAULT 0.0,
    total_yearly      DOUBLE PRECISION DEFAULT 0.0,
    architecture      JSONB,
    cost_breakdown    JSONB,
    optimization_tips JSONB,
    raw_analysis      TEXT,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ──────────────────────────────────────────────────────────────
-- Simulations Table
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS simulations (
    id                   SERIAL PRIMARY KEY,
    project_id           INTEGER NOT NULL UNIQUE REFERENCES projects(id) ON DELETE CASCADE,
    tam                  DOUBLE PRECISION DEFAULT 0.0,
    sam                  DOUBLE PRECISION DEFAULT 0.0,
    som                  DOUBLE PRECISION DEFAULT 0.0,
    roi_percentage       DOUBLE PRECISION DEFAULT 0.0,
    risk_score           DOUBLE PRECISION DEFAULT 0.0,
    payback_months       INTEGER DEFAULT 0,
    risk_factors         JSONB,
    growth_projection    JSONB,
    competitive_analysis JSONB,
    raw_analysis         TEXT,
    created_at           TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ──────────────────────────────────────────────────────────────
-- Reports Table
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS reports (
    id                SERIAL PRIMARY KEY,
    project_id        INTEGER NOT NULL UNIQUE REFERENCES projects(id) ON DELETE CASCADE,
    title             VARCHAR(500),
    executive_summary TEXT,
    content           JSONB,
    recommendations   JSONB,
    pdf_url           VARCHAR(1000),
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
