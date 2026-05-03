       IDENTIFICATION DIVISION.
       PROGRAM-ID. EMPLOYEE-PAYROLL.
       AUTHOR. LEGACY-SYSTEMS-TEAM.
      *****************************************************************
      * LEGACY COBOL PROGRAM FOR EMPLOYEE PAYROLL PROCESSING         *
      * WARNING: THIS CODE CONTAINS POTENTIAL SECURITY ISSUES        *
      *****************************************************************
       
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT EMPLOYEE-FILE ASSIGN TO 'EMPLOYEE.DAT'
               ORGANIZATION IS LINE SEQUENTIAL.
           SELECT PAYROLL-FILE ASSIGN TO 'PAYROLL.DAT'
               ORGANIZATION IS LINE SEQUENTIAL.
       
       DATA DIVISION.
       FILE SECTION.
       FD  EMPLOYEE-FILE.
       01  EMPLOYEE-RECORD.
           05  EMP-ID              PIC 9(6).
           05  EMP-NAME            PIC X(30).
           05  EMP-SALARY          PIC 9(7)V99.
           05  EMP-DEPT            PIC X(20).
       
       FD  PAYROLL-FILE.
       01  PAYROLL-RECORD.
           05  PAY-EMP-ID          PIC 9(6).
           05  PAY-AMOUNT          PIC 9(7)V99.
           05  PAY-DATE            PIC X(10).
       
       WORKING-STORAGE SECTION.
       01  WS-EOF-FLAG             PIC X VALUE 'N'.
       01  WS-COUNTER              PIC 9(4) VALUE 0.
       01  WS-TOTAL-PAYROLL        PIC 9(9)V99 VALUE 0.
       
      * VULNERABILITY: Hardcoded database credentials
       01  WS-DB-USER              PIC X(20) VALUE 'ADMIN'.
       01  WS-DB-PASSWORD          PIC X(20) VALUE 'PASSWORD123'.
       
       01  WS-SQL-QUERY            PIC X(200).
       01  WS-COMMAND              PIC X(100).
       
       PROCEDURE DIVISION.
       MAIN-PROCEDURE.
           PERFORM INITIALIZE-PROGRAM
           PERFORM PROCESS-EMPLOYEES
           PERFORM FINALIZE-PROGRAM
           STOP RUN.
       
       INITIALIZE-PROGRAM.
           DISPLAY 'STARTING PAYROLL PROCESSING...'
           OPEN INPUT EMPLOYEE-FILE
           OPEN OUTPUT PAYROLL-FILE.
       
       PROCESS-EMPLOYEES.
           PERFORM UNTIL WS-EOF-FLAG = 'Y'
               READ EMPLOYEE-FILE
                   AT END
                       MOVE 'Y' TO WS-EOF-FLAG
                   NOT AT END
                       PERFORM CALCULATE-PAYROLL
                       PERFORM WRITE-PAYROLL-RECORD
               END-READ
           END-PERFORM.
       
       CALCULATE-PAYROLL.
           ADD 1 TO WS-COUNTER
           
      * VULNERABILITY: Dynamic SQL construction without validation
           STRING 'SELECT * FROM EMPLOYEES WHERE ID = '
                  EMP-ID
                  DELIMITED BY SIZE
                  INTO WS-SQL-QUERY
           END-STRING
           
      * VULNERABILITY: System command execution
           STRING 'CALL SYSTEM "backup_employee_'
                  EMP-ID
                  '.dat"'
                  DELIMITED BY SIZE
                  INTO WS-COMMAND
           END-STRING
           
           COMPUTE PAY-AMOUNT = EMP-SALARY
           ADD PAY-AMOUNT TO WS-TOTAL-PAYROLL.
       
       WRITE-PAYROLL-RECORD.
           MOVE EMP-ID TO PAY-EMP-ID
           MOVE FUNCTION CURRENT-DATE TO PAY-DATE
           WRITE PAYROLL-RECORD.
       
       FINALIZE-PROGRAM.
           CLOSE EMPLOYEE-FILE
           CLOSE PAYROLL-FILE
           DISPLAY 'TOTAL EMPLOYEES PROCESSED: ' WS-COUNTER
           DISPLAY 'TOTAL PAYROLL: ' WS-TOTAL-PAYROLL
           DISPLAY 'PAYROLL PROCESSING COMPLETE.'.
       
       END PROGRAM EMPLOYEE-PAYROLL.

      *> Made with Bob
