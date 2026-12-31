# Picard, the next-generation MusicBrainz tagger
#
# Copyright (C) 2026 Laurent Monin
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation; either version 2
# of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, see <https://www.gnu.org/licenses/>.

"""Tests for the background setting on the Cover Art Box options page."""

from types import SimpleNamespace

from picard.options import CoverArtBoxBackground

import pytest

from picard.ui.options.interface_cover_art_box import InterfaceCoverArtBoxOptionsPage


@pytest.fixture
def config(monkeypatch):
    config = SimpleNamespace(
        setting={
            'cover_art_box_background': CoverArtBoxBackground.CD,
            'show_cover_art_details': False,
            'show_cover_art_details_type': False,
            'show_cover_art_details_filesize': True,
            'show_cover_art_details_dimensions': True,
            'show_cover_art_details_mimetype': True,
        }
    )
    monkeypatch.setattr('picard.ui.options.interface_cover_art_box.get_config', lambda: config)
    monkeypatch.setattr('picard.ui.options.tagger_instance', lambda: None)
    return config


@pytest.fixture
def page(qapp, config):
    return InterfaceCoverArtBoxOptionsPage()


@pytest.mark.parametrize('style', list(CoverArtBoxBackground))
def test_background_round_trip(page, config, style) -> None:
    config.setting['cover_art_box_background'] = style
    page.load()
    assert page.ui.cover_art_box_background.currentData() == style

    config.setting['cover_art_box_background'] = None
    page.save()
    assert config.setting['cover_art_box_background'] == style


def test_background_changed_in_the_page_is_saved(page, config) -> None:
    page.load()
    page.ui.cover_art_box_background.setCurrentIndex(
        page.ui.cover_art_box_background.findData(CoverArtBoxBackground.TRANSPARENT)
    )
    page.save()
    assert config.setting['cover_art_box_background'] == CoverArtBoxBackground.TRANSPARENT


def test_unknown_stored_background_falls_back_to_default(page, config) -> None:
    config.setting['cover_art_box_background'] = 'unknown'
    page.load()
    assert page.ui.cover_art_box_background.currentData() == CoverArtBoxBackground.CD
