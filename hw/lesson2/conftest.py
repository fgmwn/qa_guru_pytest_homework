from pathlib import Path
import pytest
from hw.lesson2.examples import TrainingAPI


def pytest_addoption(parser):
    parser.addoption('--env', choices=['dev', 'staging', 'prod'], default='dev')
    parser.addoption('--cases-dir', default=None, help='Папка с .txt/.json для динамических тестов')


def pytest_configure(config):
    # Хук конфигурации сохраняет выбранную среду для дальнейшего чтения.
    config.lesson2_env = config.getoption('--env')


@pytest.fixture
def environment(pytestconfig):
    return pytestconfig.lesson2_env


@pytest.fixture
def api_client(request):
    # indirect направляет строку роли сначала сюда, а тест получает готовый объект.
    headers_by_role = {
        'User': {'Authorization': 'Bearer training-user'},
        'Admin': {'Authorization': 'Bearer training-admin'},
        'Guest': {},
    }
    return TrainingAPI(headers_by_role[request.param])


def pytest_generate_tests(metafunc):
    if 'case_file' not in metafunc.fixturenames:
        return
    configured = metafunc.config.getoption('--cases-dir')
    directory = Path(configured).expanduser() if configured else Path(__file__).parent / 'cases'
    if not directory.is_dir():
        raise pytest.UsageError(f'Папка сценариев не найдена: {directory}')
    files = sorted((p.resolve() for p in directory.iterdir()
                    if p.is_file() and p.suffix.lower() in {'.txt', '.json'}), key=lambda p: p.name)
    if not files:
        raise pytest.UsageError(f'В папке нет .txt или .json: {directory}')
    # Параметры формируются при сборе тестов, а не в цикле внутри одного теста.
    metafunc.parametrize('case_file', files, ids=[p.name for p in files])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == 'call' and report.failed:
        print(f'\n[lesson2] Упал {report.nodeid}: {call.excinfo.value}', flush=True)
