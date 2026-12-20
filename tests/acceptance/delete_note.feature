Feature: Delete a note
  As a person using the notes list
  I want a Delete button next to each note
  So I can remove notes I no longer need

  Scenario: Every note has its own Delete button
    Given the list shows the notes "A", "B" and "C"
    When I look at the list
    Then every note has its own Delete button

  Scenario: Deleting one note leaves the others
    Given the list shows the notes "A", "B" and "C"
    When I click Delete on "B"
    Then I am taken back to the list
    And the list shows "C" then "A"
    And the list does not show "B"

  Scenario: A deleted note stays gone
    Given the list shows the notes "A", "B" and "C"
    When I click Delete on "B"
    And I reload the list
    Then the list shows "C" then "A"
    And the list does not show "B"

  Scenario: Deleting the only note shows the empty message
    Given the list shows the notes "A"
    When I click Delete on "A"
    Then I am taken back to the list
    And the list shows "No notes yet."

  Scenario: Deleting a note that is already gone
    Given the list shows the notes "A", "B" and "C"
    When I click Delete on "B" and then click the same Delete button again
    Then I am taken back to the list
    And I see no error
    And the list shows "C" then "A"

  Scenario: Notes with identical text
    Given the list shows the notes "Same", "Same" and "Other"
    When I click Delete on the first "Same"
    Then the list shows "Other" then "Same"
