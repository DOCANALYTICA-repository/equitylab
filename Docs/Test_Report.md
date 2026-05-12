# EquityLab Test Report

- Exit status: 1
- Total collected outcomes: 107
- Passed: 81
- Failed: 26
- Errors: 0
- Skipped: 0
- XFailed: 0
- XPassed: 0

## Failures
- tests/test_ui_ux.py::OnboardingTests::test_01_onboarding_modal_appears_for_new_user
```text
self = <test_ui_ux.OnboardingTests testMethod=test_01_onboarding_modal_appears_for_new_user>

    def test_01_onboarding_modal_appears_for_new_user(self):
        """Test that onboarding modal appears for first-time users"""
        # Clear localStorage to simulate new user
        self.driver.execute_script("localStorage.clear()")
        self.driver.refresh()
        time.sleep(1)
    
        # Check if onboarding modal exists
>       modal = self.driver.find_element(By.ID, "onboarding-modal")

tests/test_ui_ux.py:65: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bf86e0>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="onboarding-modal"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001045cc5b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001045c4488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x00000001040879f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x00000001040d0220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x000000010410f9ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x00000001040c5c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010458a1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010458d90c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x000000010456f100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010458e18c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x000000010455fbac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001045b3258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001045b33b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001045c40e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::OnboardingTests::test_02_onboarding_can_be_closed
```text
self = <test_ui_ux.OnboardingTests testMethod=test_02_onboarding_can_be_closed>

    def test_02_onboarding_can_be_closed(self):
        """Test that onboarding modal can be closed"""
        # Clear localStorage to show modal
        self.driver.execute_script("localStorage.clear()")
        self.driver.refresh()
        time.sleep(1)
    
        # Click "Get Started" button
>       get_started = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Get Started')]"))
        )

tests/test_ui_ux.py:80: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.support.wait.WebDriverWait (session="68507bb065295dbeaad5d539a5681d88")>
method = <function element_to_be_clickable.<locals>._predicate at 0x116be6520>
message = ''

    def until(self, method: Callable[[D], Literal[False] | T], message: str = "") -> T:
        """Wait until the method returns a value that is not False.
    
        Calls the method provided with the driver as an argument until the
        return value does not evaluate to ``False``.
    
        Args:
            method: A callable object that takes a WebDriver instance as an
                argument.
            message: Optional message for TimeoutException.
    
        Returns:
            The result of the last call to `method`.
    
        Raises:
            TimeoutException: If 'method' does not return a truthy value within
                the WebDriverWait object's timeout.
    
        Example:
            >>> from selenium.webdriver.common.by import By
            >>> from selenium.webdriver.support.ui import WebDriverWait
            >>> from selenium.webdriver.support import expected_conditions as EC
            >>>
            >>> # Wait until an element is visible on the page
            >>> wait = WebDriverWait(driver, 10)
            >>> element = wait.until(EC.visibility_of_element_located((By.ID, "exampleId")))
            >>> print(element.text)
        """
        screen = None
        stacktrace = None
    
        end_time = time.monotonic() + self._timeout
        while True:
            try:
                value = method(self._driver)
                if value:
                    return value
            except self._ignored_exceptions as exc:
                screen = getattr(exc, "screen", None)
                stacktrace = getattr(exc, "stacktrace", None)
            if time.monotonic() > end_time:
                break
            time.sleep(self._poll)
>       raise TimeoutException(message, screen, stacktrace)
E       selenium.common.exceptions.TimeoutException: Message: 
E       Stacktrace:
E       0   chromedriver                        0x00000001045cc5b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001045c4488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x00000001040879f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x00000001040d0220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x000000010410f9ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x00000001040c5c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010458a1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010458d90c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x000000010456f100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010458e18c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x000000010455fbac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001045b3258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001045b33b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001045c40e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/support/wait.py:121: TimeoutException
```

- tests/test_ui_ux.py::OnboardingTests::test_03_onboarding_dont_show_again_works
```text
self = <test_ui_ux.OnboardingTests testMethod=test_03_onboarding_dont_show_again_works>

    def test_03_onboarding_dont_show_again_works(self):
        """Test that 'don't show again' checkbox works"""
        # Clear localStorage
        self.driver.execute_script("localStorage.clear()")
        self.driver.refresh()
        time.sleep(1)
    
        # Check "don't show again"
>       checkbox = self.driver.find_element(By.ID, "dont-show-again")

tests/test_ui_ux.py:99: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bf86e0>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="dont-show-again"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001045cc5b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001045c4488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x00000001040879f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x00000001040d0220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x000000010410f9ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x00000001040c5c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010458a1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010458d90c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x000000010456f100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010458e18c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x000000010455fbac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001045b3258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001045b33b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001045c40e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::OnboardingTests::test_04_contextual_help_icons_present
```text
self = <test_ui_ux.OnboardingTests testMethod=test_04_contextual_help_icons_present>

    def test_04_contextual_help_icons_present(self):
        """Test that help icons are present next to key fields"""
        # Close onboarding if present
        self.driver.execute_script("localStorage.setItem('equitylab_onboarding_complete', 'true')")
        self.driver.refresh()
        time.sleep(0.5)
    
        help_icons = self.driver.find_elements(By.CLASS_NAME, "help-icon")
>       self.assertGreater(len(help_icons), 0, "Should have at least one help icon")
E       AssertionError: 0 not greater than 0 : Should have at least one help icon

tests/test_ui_ux.py:124: AssertionError
```

- tests/test_ui_ux.py::OnboardingTests::test_05_analysis_type_descriptions_present
```text
self = <test_ui_ux.OnboardingTests testMethod=test_05_analysis_type_descriptions_present>

    def test_05_analysis_type_descriptions_present(self):
        """Test that analysis types have explanatory descriptions"""
        analysis_descriptions = self.driver.find_elements(By.CLASS_NAME, "analysis-description")
>       self.assertGreaterEqual(len(analysis_descriptions), 3, "Should have descriptions for 3 analysis types")
E       AssertionError: 0 not greater than or equal to 3 : Should have descriptions for 3 analysis types

tests/test_ui_ux.py:129: AssertionError
```

- tests/test_ui_ux.py::FormValidationTests::test_01_ticker_input_validation_valid_format
```text
self = <test_ui_ux.FormValidationTests testMethod=test_01_ticker_input_validation_valid_format>

    def test_01_ticker_input_validation_valid_format(self):
        """Test that valid ticker format shows success indicator"""
>       ticker_input = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:137: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bfd090>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001050905b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000105088488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104b4b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104b94220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x0000000104bd39ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104b89c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010504e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010505190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105033100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010505218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105023bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x0000000105077258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001050773b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001050880e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::FormValidationTests::test_02_ticker_input_validation_invalid_format
```text
self = <test_ui_ux.FormValidationTests testMethod=test_02_ticker_input_validation_invalid_format>

    def test_02_ticker_input_validation_invalid_format(self):
        """Test that invalid ticker format shows warning"""
>       ticker_input = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:148: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bfd090>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001050905b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000105088488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104b4b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104b94220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x0000000104bd39ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104b89c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010504e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010505190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105033100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010505218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105023bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x0000000105077258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001050773b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001050880e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::FormValidationTests::test_03_ticker_auto_uppercase
```text
self = <test_ui_ux.FormValidationTests testMethod=test_03_ticker_auto_uppercase>

    def test_03_ticker_auto_uppercase(self):
        """Test that ticker input automatically converts to uppercase"""
>       ticker_input = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:159: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bfd090>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001050905b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000105088488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104b4b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104b94220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x0000000104bd39ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104b89c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010504e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010505190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105033100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010505218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105023bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x0000000105077258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001050773b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001050880e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::FormValidationTests::test_04_recent_searches_displayed
```text
self = <test_ui_ux.FormValidationTests testMethod=test_04_recent_searches_displayed>

    def test_04_recent_searches_displayed(self):
        """Test that recent searches are displayed if they exist"""
        # Add a recent search to localStorage
        self.driver.execute_script("""
            localStorage.setItem('equitylab_recent_searches', JSON.stringify(['RELIANCE.NS', 'TCS.NS']));
        """)
        self.driver.refresh()
        time.sleep(0.5)
    
>       recent_container = self.driver.find_element(By.ID, "recentSearchesContainer")

tests/test_ui_ux.py:175: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bfd090>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="recentSearchesContainer"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001050905b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000105088488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104b4b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104b94220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x0000000104bd39ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104b89c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010504e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010505190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105033100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010505218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105023bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x0000000105077258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001050773b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001050880e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::FormValidationTests::test_05_weight_sliders_update_display
```text
self = <test_ui_ux.FormValidationTests testMethod=test_05_weight_sliders_update_display>

    def test_05_weight_sliders_update_display(self):
        """Test that moving weight sliders updates displayed values"""
>       slider = self.driver.find_element(By.ID, "weight_roe")

tests/test_ui_ux.py:181: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bfd090>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="weight_roe"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001050905b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000105088488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104b4b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104b94220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x0000000104bd39ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104b89c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010504e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010505190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105033100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010505218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105023bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x0000000105077258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001050773b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001050880e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::InteractivityTests::test_01_tooltip_terms_are_marked
```text
self = <test_ui_ux.InteractivityTests testMethod=test_01_tooltip_terms_are_marked>

    def test_01_tooltip_terms_are_marked(self):
        """Test that technical terms are marked with tooltip class"""
        # First run an analysis to get results with tooltips
>       self._run_quick_analysis()

tests/test_ui_ux.py:198: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
tests/test_ui_ux.py:213: in _run_quick_analysis
    ticker = self.driver.find_element(By.ID, "stock_ticker")
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bfd310>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x0000000100c685b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000100c60488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x00000001007239f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x000000010076c220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001007ab9ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000100761c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x0000000100c261b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x0000000100c2990c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000100c0b100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x0000000100c2a18c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000100bfbbac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x0000000100c4f258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x0000000100c4f3b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x0000000100c600e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::InteractivityTests::test_02_keyboard_shortcuts_button_present
```text
self = <test_ui_ux.InteractivityTests testMethod=test_02_keyboard_shortcuts_button_present>

    def test_02_keyboard_shortcuts_button_present(self):
        """Test that keyboard shortcuts button is present"""
        shortcut_btn = self.driver.find_elements(By.CLASS_NAME, "keyboard-shortcuts-trigger")
>       self.assertGreater(len(shortcut_btn), 0, "Keyboard shortcuts button should be present")
E       AssertionError: 0 not greater than 0 : Keyboard shortcuts button should be present

tests/test_ui_ux.py:209: AssertionError
```

- tests/test_ui_ux.py::AccessibilityTests::test_01_skip_to_main_link_present
```text
self = <test_ui_ux.AccessibilityTests testMethod=test_01_skip_to_main_link_present>

    def test_01_skip_to_main_link_present(self):
        """Test that skip-to-main-content link exists"""
>       skip_link = self.driver.find_element(By.ID, "skip-to-main")

tests/test_ui_ux.py:226: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116b9f100>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="skip-to-main"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001054e05b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001054d8488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104f9b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104fe4220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001050239ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104fd9c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010549e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x00000001054a190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105483100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x00000001054a218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105473bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001054c7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001054c73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001054d80e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::AccessibilityTests::test_02_form_inputs_have_labels
```text
self = <test_ui_ux.AccessibilityTests testMethod=test_02_form_inputs_have_labels>

    def test_02_form_inputs_have_labels(self):
        """Test that all form inputs have associated labels"""
>       ticker_input = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:234: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116b9f100>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001054e05b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001054d8488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104f9b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104fe4220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001050239ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104fd9c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010549e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x00000001054a190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105483100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x00000001054a218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105473bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001054c7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001054c73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001054d80e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::AccessibilityTests::test_04_range_sliders_have_aria_attributes
```text
self = <test_ui_ux.AccessibilityTests testMethod=test_04_range_sliders_have_aria_attributes>

    def test_04_range_sliders_have_aria_attributes(self):
        """Test that range sliders have proper ARIA attributes"""
>       slider = self.driver.find_element(By.ID, "weight_roe")

tests/test_ui_ux.py:247: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116b9f100>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="weight_roe"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001054e05b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001054d8488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000104f9b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000104fe4220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001050239ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000104fd9c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010549e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x00000001054a190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000105483100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x00000001054a218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000105473bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001054c7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001054c73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001054d80e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::AccessibilityTests::test_05_keyboard_navigation_focus_visible
```text
self = <test_ui_ux.AccessibilityTests testMethod=test_05_keyboard_navigation_focus_visible>

    def test_05_keyboard_navigation_focus_visible(self):
        """Test that keyboard navigation shows focus indicators"""
        # Press Tab to start keyboard navigation
        body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.TAB)
        time.sleep(0.2)
    
        # Body should have keyboard-navigation class
        body_classes = body.get_attribute("class")
>       self.assertIn("keyboard-navigation", body_classes,
                     "Body should have keyboard-navigation class when using Tab")
E       AssertionError: 'keyboard-navigation' not found in 'bg-dark-page text-text-primary font-sans antialiased min-h-screen' : Body should have keyboard-navigation class when using Tab

tests/test_ui_ux.py:263: AssertionError
```

- tests/test_ui_ux.py::AccessibilityTests::test_06_screen_reader_announcer_present
```text
self = <test_ui_ux.AccessibilityTests testMethod=test_06_screen_reader_announcer_present>

    def test_06_screen_reader_announcer_present(self):
        """Test that screen reader live region exists"""
        announcer = self.driver.find_elements(By.ID, "sr-announcer")
>       self.assertGreater(len(announcer), 0, "Screen reader announcer should be present")
E       AssertionError: 0 not greater than 0 : Screen reader announcer should be present

tests/test_ui_ux.py:269: AssertionError
```

- tests/test_ui_ux.py::MobileResponsivenessTests::test_01_mobile_viewport_detection
```text
self = <test_ui_ux.MobileResponsivenessTests testMethod=test_01_mobile_viewport_detection>

    def test_01_mobile_viewport_detection(self):
        """Test that mobile viewport is detected and class is added"""
        # Resize to mobile
        self.driver.set_window_size(375, 667)  # iPhone size
        time.sleep(0.5)
    
        body = self.driver.find_element(By.TAG_NAME, "body")
        body_classes = body.get_attribute("class")
>       self.assertIn("mobile-viewport", body_classes,
                     "Body should have mobile-viewport class on mobile")
E       AssertionError: 'mobile-viewport' not found in 'bg-dark-page text-text-primary font-sans antialiased min-h-screen' : Body should have mobile-viewport class on mobile

tests/test_ui_ux.py:286: AssertionError
```

- tests/test_ui_ux.py::MobileResponsivenessTests::test_02_mobile_bottom_nav_appears_on_mobile
```text
self = <test_ui_ux.MobileResponsivenessTests testMethod=test_02_mobile_bottom_nav_appears_on_mobile>

    def test_02_mobile_bottom_nav_appears_on_mobile(self):
        """Test that mobile bottom navigation appears on small screens"""
        # Resize to mobile
        self.driver.set_window_size(375, 667)
    
        # Run quick analysis to show results
>       ticker = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:295: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116cc0b00>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001046d05b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x00000001046c8488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x000000010418b9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x00000001041d4220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001042139ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x00000001041c9c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x000000010468e1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x000000010469190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x0000000104673100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x000000010469218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x0000000104663bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001046b7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001046b73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001046c80e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::ProgressiveDisclosureTests::test_01_collapsible_sections_can_expand_collapse
```text
self = <test_ui_ux.ProgressiveDisclosureTests testMethod=test_01_collapsible_sections_can_expand_collapse>

    def test_01_collapsible_sections_can_expand_collapse(self):
        """Test that collapsible sections work (when results are loaded)"""
        # This test requires actual results, so we'll test the mechanism exists
        collapsible_script = self.driver.execute_script("""
            return typeof toggleSection !== 'undefined';
        """)
>       self.assertTrue(collapsible_script, "toggleSection function should be defined")
E       AssertionError: False is not true : toggleSection function should be defined

tests/test_ui_ux.py:336: AssertionError
```

- tests/test_ui_ux.py::ProgressiveDisclosureTests::test_02_expand_all_collapse_all_functions_exist
```text
self = <test_ui_ux.ProgressiveDisclosureTests testMethod=test_02_expand_all_collapse_all_functions_exist>

    def test_02_expand_all_collapse_all_functions_exist(self):
        """Test that expand/collapse all functions are defined"""
        expand_all = self.driver.execute_script("return typeof expandAllSections !== 'undefined';")
        collapse_all = self.driver.execute_script("return typeof collapseAllSections !== 'undefined';")
    
>       self.assertTrue(expand_all, "expandAllSections should be defined")
E       AssertionError: False is not true : expandAllSections should be defined

tests/test_ui_ux.py:343: AssertionError
```

- tests/test_ui_ux.py::ProgressiveDisclosureTests::test_03_quick_summary_function_exists
```text
self = <test_ui_ux.ProgressiveDisclosureTests testMethod=test_03_quick_summary_function_exists>

    def test_03_quick_summary_function_exists(self):
        """Test that quick summary function is defined"""
        result = self.driver.execute_script("return typeof createQuickSummary !== 'undefined';")
>       self.assertTrue(result, "createQuickSummary function should be defined")
E       AssertionError: False is not true : createQuickSummary function should be defined

tests/test_ui_ux.py:349: AssertionError
```

- tests/test_ui_ux.py::FormSubmissionTests::test_01_form_submits_with_valid_input
```text
self = <test_ui_ux.FormSubmissionTests testMethod=test_01_form_submits_with_valid_input>

    def test_01_form_submits_with_valid_input(self):
        """Test that form submits when all inputs are valid"""
>       ticker = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:357: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bc2580>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001015105b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000101508488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000100fcb9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000101014220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001010539ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000101009c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x00000001014ce1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x00000001014d190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x00000001014b3100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x00000001014d218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x00000001014a3bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001014f7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001014f73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001015080e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::FormSubmissionTests::test_02_loading_state_shows_during_submission
```text
self = <test_ui_ux.FormSubmissionTests testMethod=test_02_loading_state_shows_during_submission>

    def test_02_loading_state_shows_during_submission(self):
        """Test that loading indicators appear during submission"""
>       ticker = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:377: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bc2580>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001015105b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000101508488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000100fcb9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000101014220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001010539ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000101009c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x00000001014ce1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x00000001014d190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x00000001014b3100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x00000001014d218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x00000001014a3bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001014f7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001014f73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001015080e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::FormSubmissionTests::test_03_error_handling_for_invalid_ticker
```text
self = <test_ui_ux.FormSubmissionTests testMethod=test_03_error_handling_for_invalid_ticker>

    def test_03_error_handling_for_invalid_ticker(self):
        """Test that errors are displayed for invalid tickers"""
>       ticker = self.driver.find_element(By.ID, "stock_ticker")

tests/test_ui_ux.py:396: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:802: in find_element
    return self.execute(Command.FIND_ELEMENT, {"using": by, "value": value})["value"]
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/webdriver.py:432: in execute
    self.error_handler.check_response(response)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <selenium.webdriver.remote.errorhandler.ErrorHandler object at 0x116bc2580>
response = {'status': 404, 'value': '{"value":{"error":"no such element","message":"no such element: Unable to locate element: {\...00019171bc08 _pthread_start + 136\\n15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8\\n"}}'}

    def check_response(self, response: dict[str, Any]) -> None:
        """Check that a JSON response from the WebDriver does not have an error.
    
        Args:
            response: The JSON response from the WebDriver server as a dictionary
                object.
    
        Raises:
            WebDriverException: If the response contains an error message.
        """
        status = response.get("status", None)
        if not status or status == ErrorCode.SUCCESS:
            return
        value = None
        message = response.get("message", "")
        screen: str = response.get("screen", "")
        stacktrace = None
        if isinstance(status, int):
            value_json = response.get("value", None)
            if value_json and isinstance(value_json, str):
                try:
                    value = json.loads(value_json)
                    if isinstance(value, dict):
                        if len(value) == 1:
                            value = value["value"]
                        status = value.get("error", None)
                        if not status:
                            status = value.get("status", ErrorCode.UNKNOWN_ERROR)
                            message = value.get("value") or value.get("message")
                            if not isinstance(message, str):
                                value = message
                                message = message.get("message") if isinstance(message, dict) else None
                        else:
                            message = value.get("message", None)
                except ValueError:
                    pass
    
        exception_class: type[WebDriverException]
        e = ErrorCode()
        error_codes = [item for item in dir(e) if not item.startswith("__")]
        for error_code in error_codes:
            error_info = getattr(ErrorCode, error_code)
            if isinstance(error_info, list) and status in error_info:
                exception_class = getattr(ExceptionMapping, error_code, WebDriverException)
                break
        else:
            exception_class = WebDriverException
    
        if not value:
            value = response["value"]
        if isinstance(value, str):
            raise exception_class(value)
        if message == "" and "message" in value:
            message = value["message"]
    
        screen = None  # type: ignore[assignment]
        if "screen" in value:
            screen = value["screen"]
    
        stacktrace = None
        st_value = value.get("stackTrace") or value.get("stacktrace")
        if st_value:
            if isinstance(st_value, str):
                stacktrace = st_value.split("\n")
            else:
                stacktrace = []
                try:
                    for frame in st_value:
                        line = frame.get("lineNumber", "")
                        file = frame.get("fileName", "<anonymous>")
                        if line:
                            file = f"{file}:{line}"
                        meth = frame.get("methodName", "<anonymous>")
                        if "className" in frame:
                            meth = f"{frame['className']}.{meth}"
                        msg = "    at %s (%s)"
                        msg = msg % (meth, file)
                        stacktrace.append(msg)
                except TypeError:
                    pass
        if exception_class == UnexpectedAlertPresentException:
            alert_text = None
            if "data" in value:
                alert_text = value["data"].get("text")
            elif "alert" in value:
                alert_text = value["alert"].get("text")
            raise exception_class(message, screen, stacktrace, alert_text)  # type: ignore[call-arg]  # mypy is not smart enough here
>       raise exception_class(message, screen, stacktrace)
E       selenium.common.exceptions.NoSuchElementException: Message: no such element: Unable to locate element: {"method":"css selector","selector":"[id="stock_ticker"]"}
E         (Session info: chrome=148.0.7778.97); For documentation on this error, please visit: https://www.selenium.dev/documentation/webdriver/troubleshooting/errors#nosuchelementexception
E       Stacktrace:
E       0   chromedriver                        0x00000001015105b0 cxxbridge1$str$ptr + 3217728
E       1   chromedriver                        0x0000000101508488 cxxbridge1$str$ptr + 3184664
E       2   chromedriver                        0x0000000100fcb9f0 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 75404
E       3   chromedriver                        0x0000000101014220 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 372412
E       4   chromedriver                        0x00000001010539ac _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 632392
E       5   chromedriver                        0x0000000101009c10 _RNvCsiKAbIcglKMQ_7___rustc35___rust_no_alloc_shim_is_unstable_v2 + 329900
E       6   chromedriver                        0x00000001014ce1b0 cxxbridge1$str$ptr + 2946368
E       7   chromedriver                        0x00000001014d190c cxxbridge1$str$ptr + 2960540
E       8   chromedriver                        0x00000001014b3100 cxxbridge1$str$ptr + 2835600
E       9   chromedriver                        0x00000001014d218c cxxbridge1$str$ptr + 2962716
E       10  chromedriver                        0x00000001014a3bac cxxbridge1$str$ptr + 2772796
E       11  chromedriver                        0x00000001014f7258 cxxbridge1$str$ptr + 3114472
E       12  chromedriver                        0x00000001014f73b8 cxxbridge1$str$ptr + 3114824
E       13  chromedriver                        0x00000001015080e0 cxxbridge1$str$ptr + 3183728
E       14  libsystem_pthread.dylib             0x000000019171bc08 _pthread_start + 136
E       15  libsystem_pthread.dylib             0x0000000191716ba8 thread_start + 8

/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/selenium/webdriver/remote/errorhandler.py:232: NoSuchElementException
```

- tests/test_ui_ux.py::JavaScriptModuleTests::test_01_all_core_modules_loaded
```text
self = <test_ui_ux.JavaScriptModuleTests testMethod=test_01_all_core_modules_loaded>

    def test_01_all_core_modules_loaded(self):
        """Test that all 17 JavaScript modules loaded without errors"""
        # Check for key functions from each module
        modules_check = self.driver.execute_script("""
            return {
                utils: typeof escapeHtml !== 'undefined',
                components: typeof createCard !== 'undefined',
                quizHandler: typeof renderQuiz !== 'undefined',
                dataHelpers: typeof getDominantSignals !== 'undefined',
                renderFundamental: typeof renderFundamentalAnalysis !== 'undefined',
                renderTechnical: typeof renderTechnicalAnalysis !== 'undefined',
                renderIndustry: typeof renderIndustryContext !== 'undefined',
                renderAttribution: typeof renderAttribution !== 'undefined',
                renderJudgment: typeof renderAnalystJudgmentWorkspace !== 'undefined',
                resultsRenderer: typeof renderResults !== 'undefined',
                formHandler: typeof handleFormSubmission !== 'undefined',
                formEnhancements: typeof validateTickerInput !== 'undefined',
                progressiveDisclosure: typeof createCollapsibleSection !== 'undefined',
                interactivity: typeof initializeTooltips !== 'undefined',
                accessibility: typeof announceToScreenReader !== 'undefined',
                userGuidance: typeof showOnboarding !== 'undefined',
                mobile: typeof initializeMobileEnhancements !== 'undefined'
            };
        """)
    
        for module_name, loaded in modules_check.items():
>           self.assertTrue(loaded, f"{module_name} module should be loaded")
E           AssertionError: False is not true : accessibility module should be loaded

tests/test_ui_ux.py:441: AssertionError
```

