# Testing: ??

TEST_HTML = """
<!DOCTYPE html>
<html>
<body>
<ul id="tree" role="tree" tabindex="0">
  <x-li id="before" role="none">
    <template shadowrootmode="open" shadowrootreferencetarget="target_before">
      <li id="target_before" role="treeitem" tabindex="0" aria-expanded="false">
        Major
      </li>
    </template>
  </x-li>
  <x-li role="none">
    <template shadowrootmode="open" shadowrootreferencetarget="target">
      <li id="target" role="treeitem" tabindex="0" aria-expanded="true">
        Minor
      </li>
    </template>
  </x-li>
  <ul role="group">
    <x-li role="none">
      <template shadowrootmode="open" shadowrootreferencetarget="target">
        <li id="target" role="treeitem" tabindex="0">
          Minor Seventh
        </li>
      </template>
    </x-li>
    <x-li id="after" role="none">
      <template shadowrootmode="open" shadowrootreferencetarget="target_after">
        <li id="target_after" role="treeitem" tabindex="0">
          Minor Ninth
        </li>
      </template>
    </x-li>
  </ul>
</ul>
</body>
</html>
"""

def test_atspi(atspi, session, inline):
    session.url = inline(TEST_HTML)

    # Spec:
    # Property: Name: <value>
    # Relation: ??
    # Reverse Relation: ??

    tree = atspi.find_node("tree", session.url)

    def focus_tree():
        session.execute_script("tree.focus()")

    event = atspi.expect_event(
        "object:state-changed:focused", dom_id="tree",
        action=focus_tree,
    )

    assert event.detail1 == 1
    assert "STATE_FOCUSED" in atspi.get_state_list_helper(tree)

    def set_descendant_to_before():
        session.execute_script(
            "tree.setAttribute('aria-activedescendant', 'before')"
        )

    event = atspi.expect_event(
        "object:state-changed:focused", dom_id="target_before",
        action=set_descendant_to_before,
    )

    assert event.detail1 == 1
    assert "STATE_FOCUSED" in atspi.get_state_list_helper(atspi.find_node('target_before', session.url))

    def set_descendant_to_after():
        session.execute_script(
            "tree.setAttribute('aria-activedescendant', 'after')"
        )

    event = atspi.expect_event(
        "object:state-changed:focused", dom_id="target_after",
        action=set_descendant_to_after,
    )

    assert event.detail1 == 1
    assert "STATE_FOCUSED" in atspi.get_state_list_helper(atspi.find_node('target_after', session.url))

# def test_axapi(axapi, session, inline):
#     session.url = inline(TEST_HTML)
#
#     # Spec:
#     # Property: AXTitle: <value>
#     # Property: AXTitleUIElement: points to accessible node matching IDREF, if there is a single referenced element that is in the accessibility tree
#     # See also: Name Computation

# def test_ia2(ia2, session, inline):
#     session.url = inline(TEST_HTML)
#
#     # Spec:
#     # Property: accName: <value>
#     # Relation: IA2_RELATION_LABELLED_BY: points to accessible nodes matching IDREFs, if the referenced objects are in the accessibility tree
#     # Reverse Relation: IA2_RELATION_LABEL_FOR: points to element
#     # See also: Name Computation and Mapping Additional Relations

# def test_uia(uia, session, inline):
#     session.url = inline(TEST_HTML)
#
#     # Spec:
#     # Property: Name: <value>
#     # Property: LabeledBy: points to accessible nodes matching IDREFs, if the referenced objects are in the accessibility tree
#     # See also: Name Computation
