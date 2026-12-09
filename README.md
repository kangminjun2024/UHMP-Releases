# Universal Human Motion Precision (UHMP)

UHMP v1.4.1 공개 배포 저장소입니다. 웹캠 또는 영상에서 한 사람의 3D 자세를 추정하고, 관측 동작을 바탕으로 미래 스켈레톤과 가상 상황을 구성합니다.

## 다운로드와 실행

[GitHub Releases](https://github.com/kangminjun2024/UHMP-Releases/releases)에서 운영체제에 맞는 파일을 받으세요. 압축 안의 전체 폴더를 함께 유지하면 Python을 따로 설치할 필요가 없습니다.

| 운영체제 | 파일 | 실행 |
| --- | --- | --- |
| Windows 64비트 | `UHMP-v1.4.1-windows-x64.zip` | 압축을 풀고 `UHMP.exe` 실행 |
| Apple Silicon Mac | `UHMP-v1.4.1-macos-arm64.zip` | 압축을 풀고 `UHMP.app` 실행 |
| Linux x86-64 | `UHMP-v1.4.1-linux-x64.tar.gz` | 압축을 풀고 `UHMP/UHMP` 실행. Ubuntu 24.04 빌드 기준 |

macOS 번들은 Apple 공증을 받지 않은 개발 배포본입니다. Gatekeeper가 차단하면 macOS의 개인정보 보호 및 보안에서 신뢰한 파일에 대해서만 실행을 허용할 수 있습니다. 카메라 권한을 부여해야 직접 촬영할 수 있으며, 파일로 불러오는 영상의 분석은 카메라 없이 실행할 수 있습니다. Linux에서는 그래픽 세션과 Qt가 사용하는 시스템 라이브러리가 필요할 수 있습니다.

결과는 사용자 홈의 `UHMP/outputs/`에 저장됩니다. SHA-256 해시는 릴리스의 `SHA256SUMS.txt`에서 확인할 수 있습니다.

## 배포 구성

앱 로직은 소스가 포함되지 않은 CPython 3.12 바이트코드로 제공합니다. 내부 함수 일부의 이름을 바꾸고 소스 주석과 문서 문자열을 제외했습니다. 바이트코드는 역분석이 가능하며, 실행 파일과 라이브러리를 포함한 플랫폼별 배포물은 각 운영체제 러너에서 빌드합니다. 현재 산출물의 지원 대상은 Windows x64, macOS ARM64, Linux x64입니다.

재패키징에는 Python 3.12, `requirements-build.txt`, PyInstaller와 `uhmp.spec`가 필요합니다. 전달되는 실행 파일은 UI 초기화, 영상 디코딩, 관절 모델 호출, 짧은 예측·MP4 내보내기를 확인하는 스모크 테스트를 통과해야 공개됩니다.

[프로젝트 이용 조건](LICENSE) · [제3자 구성 요소](THIRD-PARTY.md)
