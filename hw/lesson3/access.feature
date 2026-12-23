Feature: Редактирование

  Scenario Outline: Доступ зависит от роли
    Given пользователь с ролью <role>
    When пользователь запрашивает доступ к редактированию
    Then результат проверки равен <result>

    Examples:
      | role  | result  |
      | admin | allowed |
      | guest | denied  |
