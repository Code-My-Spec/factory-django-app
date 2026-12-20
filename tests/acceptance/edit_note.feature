Feature: Edit a note
  As a person using the notes list
  I want to change the text of a note I already wrote
  So I can correct or update it without deleting it

  Scenario: Every note has an Edit link
    Given the list shows the notes "A", "B" and "C"
    When I look at the list
    Then every note has its own Edit link

  Scenario: The edit form shows the note's current text
    Given the list shows the notes "A", "B" and "C"
    When I follow the Edit link on "B"
    Then the form shows "B" as the text

  Scenario: Saving new text updates the list
    Given the list shows the notes "A", "B" and "C"
    When I follow the Edit link on "B"
    And I change the text to "B fixed" and save
    Then I am taken back to the list
    And the list shows "C" then "B fixed" then "A"
    And the list does not show "B"

  Scenario: Editing one note leaves the others unchanged
    Given the list shows the notes "A", "B" and "C"
    When I follow the Edit link on "A"
    And I change the text to "A2" and save
    Then the list shows "C" then "B" then "A2"

  Scenario Outline: Saving blank text is rejected
    Given the list shows the notes "A", "B"
    When I follow the Edit link on "A"
    And I change the text to "<blank>" and save
    Then I stay on the form and see "Text is required."
    And the list shows "B" then "A"

    Examples:
      | blank |
      |       |
      | (spaces) |

  Scenario: The edit form has a Cancel link
    Given the list shows the notes "A"
    When I follow the Edit link on "A"
    Then the form has a Cancel link to the list

  Scenario: Cancel discards changed text
    Given the list shows the notes "A", "B"
    When I follow the Edit link on "A"
    And I change the text to "changed" without saving
    And I choose Cancel
    Then the list shows "B" then "A"
    And the list does not show "changed"

  Scenario: Cancel after a failed save leaves the note unchanged
    Given the list shows the notes "A", "B"
    When I follow the Edit link on "A"
    And I change the text to "" and save
    And I choose Cancel
    Then the list shows "B" then "A"

  Scenario: Saving without changes leaves the note as it was
    Given the list shows the notes "A", "B"
    When I follow the Edit link on "A"
    And I save without changing anything
    Then I am taken back to the list
    And the list shows "B" then "A"

  Scenario: Editing a note that no longer exists
    Given the list shows the notes "A", "B"
    When I follow the Edit link on "A"
    And that note is deleted in another tab
    Then opening the edit form shows "not found"
    And saving the edit shows "not found"
    And the list shows "B"
