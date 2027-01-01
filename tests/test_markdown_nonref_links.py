from pre_commit_hooks.markdown_detect_nonref_links import main


def test_failing_file():
    ret = main(['tests/harness/nonrefs.md', 'tests/harness/refs.md'])
    assert ret == 1


def test_passing_file():
    ret = main(['tests/harness/refs.md'])
    assert ret == 0


def test_same_page_anchors_are_ignored(tmp_path, capsys):
    doc = tmp_path / 'anchors.md'
    doc.write_text(
        '[Title](#title)\n'
        '[Top](#top) [Next]( <#next> ) [Mail](mailto:me@example.com)\n',
    )

    assert main([str(doc)]) == 0
    assert capsys.readouterr().err == ''


def test_links_to_other_pages_still_reported_next_to_anchors(tmp_path, capsys):
    doc = tmp_path / 'mixed.md'
    doc.write_text(
        '[Top](#top) [Guide](guide.md#setup)\n'
        '[Site](https://example.com/#intro) [Top](#top)\n',
    )

    assert main([str(doc)]) == 1
    assert capsys.readouterr().err == (
        '  - Non-ref link on line 1: [Guide](guide.md#setup)...\n'
        '  - Non-ref link on line 2: [Site](https://example.com/#intro)...\n'
    )
