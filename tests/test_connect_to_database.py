#!/usr/bin/env python3
# coding:utf-8
# Copyright (C) 2026 All rights reserved.
# FILENAME:    ~~/tests/test_connect_to_database.py
# VERSION:     0.0.1
# CREATED:     2026-05-02 23:52:00+07:00
# AUTHOR:      Sitt Guruvanich <aekazitt+github@gmail.com>
# DESCRIPTION: https://www.w3docs.com/snippets/python/what-is-init-py-for.html
#
# HISTORY:
# *************************************************************

import sqlalchemy
from testcontainers.postgres import PostgresContainer


def test_connect_to_database() -> None:
    """
    Create a Test Container for Postgres and get its version
    """
    with PostgresContainer("postgres:18.3") as postgres:
        engine = sqlalchemy.create_engine(
            postgres.get_connection_url()
        )
        with engine.begin() as connection:
            result = connection.execute(
                sqlalchemy.text("select version()")
            )
            version, = result.fetchone()
            assert version.startswith("PostgreSQL 18.3")
