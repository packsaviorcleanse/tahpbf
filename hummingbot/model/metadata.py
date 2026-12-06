#!/usr/bin/env python
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh

from sqlalchemy import Column, Text

from . import HummingbotBase


class Metadata(HummingbotBase):
    __tablename__ = "Metadata"

    key = Column(Text, primary_key=True, nullable=False)
    value = Column(Text, nullable=False)

    def __repr__(self) -> str:
        return f"Metadata(key='{self.key}', value='{self.value}')"
