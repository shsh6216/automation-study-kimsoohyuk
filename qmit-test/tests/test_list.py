import pytest
import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect
import time
import re
from regi import 로그인

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
QMIT_ID = os.getenv("QMIT_ID")
QMIT_PW = os.getenv("QMIT_PW")



def test_목록_모든_쪽_제목(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.locator("#top_menu_project_search").click()

    빈_제목 = 0
    깨진_제목 = []

    마지막_쪽 = int(page.locator(".last-button").inner_text())
    
    for 쪽 in range(1, 마지막_쪽 + 1):
        page.get_by_role("button", name=str(쪽), exact=True).click()

        카드 = page.get_by_test_id("project-list-item")
        expect(카드.first).to_be_visible()

        for 한_장 in 카드.all():
            제목 = 한_장.locator("p.mt-4")
            카드_제목 = 제목.inner_text().strip()
            
            expect(제목).not_to_have_text("")

            if 카드_제목 == "":
                빈_제목 +=1

            elif "�" in 카드_제목:
                깨진_제목.append(카드_제목)

    print(f"{마지막_쪽}쪽 검사. 빈 제목 {빈_제목}건, 깨진 제목 {깨진_제목}")

def test_쪽_이동(page:Page):
    로그인(page, QMIT_ID, QMIT_PW)
    page.locator("#top_menu_project_search").click()

    page.get_by_role("button", name="2", exact=True).click()

    expect(page.locator(".paginate-buttons.number-buttons.active-page")).to_have_text("2")

    # 2페이지의 첫번쨰 카드 제목
    page.get_by_role("button", name="2", exact=True).click()
    페이지2_첫번째_카드 = page.get_by_test_id("project-list-item").locator("p.mt-4").nth(0)
    
    페이지2_제목 = 페이지2_첫번째_카드.inner_text()

    # 1페이지의 첫번째 카드 제목
    page.get_by_role("button", name="1", exact=True).click()
    페이지1_제목 = page.get_by_test_id("project-list-item").locator("p.mt-4").nth(0)

    expect(페이지1_제목).not_to_have_text(페이지2_제목)


