Feature: Note count
  As a person using the notes list
  I want to see how many notes I have above the list
  So I do not have to count them

  Scenario: Several notes show a plural count
    Given 3 notes exist
    When I open the list
    Then "3 notes" appears above the list

  Scenario: One note shows a singular count
    Given 1 note exists
    When I open the list
    Then "1 note" appears above the list

  Scenario: No notes shows no count
    Given 0 notes exist
    When I open the list
    Then no count text is shown

  Scenario: Deleting a note lowers the count
    Given 3 notes exist
    When I delete one note
    Then "2 notes" appears above the list

  Scenario: Deleting the only note removes the count
    Given 1 note exists
    When I delete one note
    Then no count text is shown
