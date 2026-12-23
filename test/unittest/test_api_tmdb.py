import tmdb


def test_get_all_changes_stops_at_max_pages(mocker):
    get = mocker.patch.object(
        tmdb.TmdbApi,
        "get_changes",
        return_value={"total_pages": 1001, "results": [{"id": 1}]},
    )

    items = tmdb.TmdbApi().get_all_changes()

    assert get.call_count == tmdb.MAX_PAGES
    assert len(items) == tmdb.MAX_PAGES
