"""
국가법령정보센터 오픈API를 사용하여 법령 정보를 가져오는 모듈
"""

import requests
import xml.etree.ElementTree as ET
from typing import List, Dict, Optional
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LawFetcher:
    """국가법령정보센터 API를 통해 법령 정보를 가져오는 클래스"""

    def __init__(self, api_key: str, base_url: str = "https://www.law.go.kr/DRF/lawService.do"):
        """
        Args:
            api_key: 국가법령정보센터 오픈API 키
            base_url: API 기본 URL
        """
        self.api_key = api_key
        self.base_url = base_url

    def search_law(self, law_name: str) -> Optional[Dict]:
        """
        법령명으로 법령을 검색

        Args:
            law_name: 검색할 법령명

        Returns:
            법령 정보 딕셔너리 또는 None
        """
        try:
            params = {
                'OC': self.api_key,
                'target': 'law',
                'type': 'XML',
                'query': law_name
            }

            logger.info(f"법령 검색 중: {law_name}")
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()

            # XML 파싱
            root = ET.fromstring(response.content)

            # 첫 번째 검색 결과 추출
            law = root.find('.//law')
            if law is None:
                logger.warning(f"검색 결과 없음: {law_name}")
                return None

            law_info = {
                'name': law.findtext('법령명한글', ''),
                'law_id': law.findtext('법령ID', ''),
                'law_type': law.findtext('법종구분', ''),
                'enact_date': law.findtext('제정일자', ''),
                'revision_date': law.findtext('최종개정일자', ''),
                'enforcement_date': law.findtext('시행일자', ''),
                'law_no': law.findtext('공포번호', ''),
                'search_date': datetime.now().isoformat()
            }

            logger.info(f"법령 정보 수집 완료: {law_info['name']}")
            return law_info

        except requests.exceptions.RequestException as e:
            logger.error(f"API 요청 실패: {law_name} - {str(e)}")
            return None
        except ET.ParseError as e:
            logger.error(f"XML 파싱 실패: {law_name} - {str(e)}")
            return None
        except Exception as e:
            logger.error(f"예상치 못한 오류: {law_name} - {str(e)}")
            return None

    def get_law_detail(self, law_id: str) -> Optional[Dict]:
        """
        법령 ID로 상세 정보 조회

        Args:
            law_id: 법령 ID

        Returns:
            상세 법령 정보 딕셔너리 또는 None
        """
        try:
            params = {
                'OC': self.api_key,
                'target': 'law',
                'type': 'XML',
                'MST': law_id
            }

            logger.info(f"법령 상세 정보 조회 중: {law_id}")
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()

            # XML 파싱
            root = ET.fromstring(response.content)

            law = root.find('.//law')
            if law is None:
                logger.warning(f"법령 상세 정보 없음: {law_id}")
                return None

            detail_info = {
                'name': law.findtext('법령명한글', ''),
                'law_id': law.findtext('법령ID', ''),
                'law_type': law.findtext('법종구분', ''),
                'enact_date': law.findtext('제정일자', ''),
                'revision_date': law.findtext('최종개정일자', ''),
                'enforcement_date': law.findtext('시행일자', ''),
                'law_no': law.findtext('공포번호', ''),
                'revision_no': law.findtext('개정번호', ''),
                'responsible_dept': law.findtext('소관부처', ''),
                'summary': law.findtext('법령요약', ''),
                'search_date': datetime.now().isoformat()
            }

            logger.info(f"법령 상세 정보 조회 완료: {detail_info['name']}")
            return detail_info

        except Exception as e:
            logger.error(f"법령 상세 조회 실패: {law_id} - {str(e)}")
            return None

    def fetch_multiple_laws(self, law_names: List[str]) -> List[Dict]:
        """
        여러 법령 정보를 한 번에 조회

        Args:
            law_names: 법령명 리스트

        Returns:
            법령 정보 리스트
        """
        results = []
        for law_name in law_names:
            law_info = self.search_law(law_name)
            if law_info:
                results.append(law_info)

        logger.info(f"총 {len(results)}개 법령 정보 수집 완료")
        return results

    def check_law_updates(self, law_name: str, last_revision_date: Optional[str] = None) -> Dict:
        """
        법령의 업데이트 여부 확인

        Args:
            law_name: 법령명
            last_revision_date: 마지막으로 확인한 개정일자 (YYYYMMDD 형식)

        Returns:
            업데이트 정보를 포함한 딕셔너리
        """
        law_info = self.search_law(law_name)

        if not law_info:
            return {
                'law_name': law_name,
                'updated': False,
                'error': '법령 정보를 찾을 수 없습니다.'
            }

        current_revision_date = law_info.get('revision_date', '')

        # 개정일자 비교
        is_updated = False
        if last_revision_date and current_revision_date:
            is_updated = current_revision_date > last_revision_date

        return {
            'law_name': law_info['name'],
            'updated': is_updated,
            'current_revision_date': current_revision_date,
            'last_revision_date': last_revision_date,
            'law_info': law_info
        }
