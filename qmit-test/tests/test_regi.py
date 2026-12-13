import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect
import time
from regi import 로그인, 등록방식, 기본정보, 근무정보, 기능_테스트_정보, 엔지니어_정보, 담당자_정보, 회사_정보, 약관동의_생성하기

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")


def test_프로젝트_등록(page:Page):
    프로젝트명 = "[자동화 교육] 등록 실습_김수혁 " + time.strftime("%m%d-%H%M%S")
    로그인(page, QMIT_ID, QMIT_PW)
    등록방식(page)
    기본정보(page, 프로젝트명)
    근무정보(page)
    기능_테스트_정보(page)
    엔지니어_정보(page)
    담당자_정보(page)
    회사_정보(page)
    약관동의_생성하기(page)

    expect(page).to_have_url(f"{BASE_URL}/project-list?pageNo=1")
    검색칸 = page.get_by_placeholder("제목을 입력해주세요.")
    검색칸.fill(프로젝트명)
    검색칸.press("Enter")
    expect(page.get_by_test_id("project-list-item")).to_have_count(1)


def test_기본정보_다음_활성화(page:Page):
    프로젝트명 = "[자동화 교육] 등록 실습_김수혁 " + time.strftime("%m%d-%H%M%S")
    로그인(page, QMIT_ID, QMIT_PW)
    page.get_by_role("button", name="프로젝트 등록", exact=True).click()
    page.get_by_test_id("sidebar-item-basic-info").click()

    # 프로젝트 명
    page.get_by_test_id("project-name-input").get_by_role("textbox").fill(프로젝트명)
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_disabled()

    # 검증 서비스
    page.get_by_test_id("job-div-cd-chips").get_by_role("button", name="기능 테스트", exact=True).click()
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_disabled()

    # 검증 대상
    page.get_by_test_id("task-div-cd-chips").get_by_role("button", name="#WEB", exact=True).click()
    expect(page.get_by_role("button", name="다음", exact=True)).to_be_enabled()

def test_활용_Tool_모달(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)

    # 기본 정보 화면에서 모달 확인
    page.get_by_role("button", name="프로젝트 등록", exact=True).click()
    page.get_by_test_id("sidebar-item-basic-info").click()

    page.get_by_test_id("open-util-modal").click()
    
    모달 = page.get_by_role("dialog")
    expect(모달).to_be_visible()

    모달.get_by_test_id("tool-option").filter(has_text="Playwright").click()
    
    모달.get_by_role("button", name="완료").click()
    expect(모달).to_be_hidden()

    # 폼 반영 확인
    expect(page.get_by_text("Playwright", exact=True)).to_be_visible()     

def test_날짜_자동_보정(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)

    # 근무 정보 화면에서 월 자동 변경 확인
    page.get_by_role("button", name="프로젝트 등록", exact=True).click()
    page.get_by_test_id("sidebar-item-work-info").click()

    # 월에 13 입력 후 12 확인
    근무일_월 = page.get_by_test_id("start-day-picker").get_by_test_id("month-input").get_by_role("textbox")
    근무일_월.fill("13"); page.keyboard.press("Tab")
    expect(근무일_월).to_have_value("12")

    # 월에 1 입력 후 01 확인
    근무일_월.clear()
    근무일_월.fill("1"); page.keyboard.press("Tab")
    expect(근무일_월).to_have_value("01")

def test_첨부_파일(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)

    # 기본 정보 화면에서 기능 테스트 선택
    page.get_by_role("button", name="프로젝트 등록", exact=True).click()
    page.get_by_test_id("sidebar-item-basic-info").click()

    page.get_by_test_id("job-div-cd-chips").get_by_role("button", name="기능 테스트", exact=True).click()

    # 기능 테스트 정보 화면에서 첨부된 파일 이름 확인
    page.get_by_test_id("sidebar-item-functional-test-info").click()

    # 파일 자료
    filepath = os.path.join(os.path.dirname(__file__), "fixtures", "Sample.jpg")
    page.get_by_test_id("project-files-input").set_input_files(filepath )
    expect(page.get_by_test_id("attached-file")).to_have_text("Sample.jpg")
    