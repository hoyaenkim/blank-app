import streamlit as st

# 페이지 제목 설정
st.title("🏪 미니 편의점 키오스크")

# 1. 초기화 및 상품목록 리스트 (세션 상태를 활용해 데이터 유지)
if "products" not in st.session_state:
    st.session_state.products = ["삼각김밥", "바나나우유", "컵라면"]
    st.session_state.prices = [1200, 1500, 1800]

if "cart" not in st.session_state:
    st.session_state.cart = []  # 담긴 상품 목록
if "total" not in st.session_state:
    st.session_state.total = 0  # 총 금액

products = st.session_state.products
prices = st.session_state.prices

# 상품 목록 보여주기
st.subheader("📋 상품 목록")
for i in range(len(products)):
    st.text(f"{i+1}. {products[i]} ({prices[i]}원)")

st.markdown("---")

# 2. 상품 선택 및 장바구니 추가
st.subheader("🛒 상품 선택")

# st.selectbox를 사용해 사용자가 안전하게 상품을 고를 수 있도록 구현
options = [f"{i+1}. {products[i]} ({prices[i]}원)" for i in range(len(products))]
selected_option = st.selectbox("구매하실 상품을 선택하세요:", options)

# 상품 선택 후 '장바구니 담기' 버튼 클릭 시 로직 처리
if st.button("장바구니에 담기"):
    # 선택한 상품의 인덱스 추출
    selected_index = options.index(selected_option)
    
    # 장바구니 및 총 금액 업데이트
    st.session_state.cart.append(products[selected_index])
    st.session_state.total += prices[selected_index]
    st.toast(f"{products[selected_index]}이(가) 장바구니에 추가되었습니다!", icon="✅")

# 현재 장바구니 상태 표시
if st.session_state.cart:
    st.info(f"현재 장바구니: {', '.join(st.session_state.cart)}")
    st.metric(label="총 결제 금액", value=f"{st.session_state.total}원")
else:
    st.write("장바구니가 비어 있습니다.")

st.markdown("---")

# 3. 결제 처리
st.subheader("💳 결제하기")

# 사용자가 지불할 금액 입력 (st.number_input)
money_paid = st.number_input("지불할 금액을 입력하세요 (원):", min_value=0, step=100)

if st.button("결제하기"):
    if st.session_state.total == 0:
        st.warning("장바구니에 담긴 상품이 없습니다.")
    elif money_paid < st.session_state.total:
        st.error(f"결제할 수 없습니다. 금액이 {st.session_state.total - money_paid}원 부족합니다.")
    else:
        change = money_paid - st.session_state.total
        st.success(f"결제 완료! 거스름돈은 {change}원입니다.")
        
        # 결제 성공 후 장바구니 초기화
        st.session_state.cart = []
        st.session_state.total = 0

# 장바구니 초기화 버튼 추가 (편의 기능)
if st.button("장바구니 비우기"):
    st.session_state.cart = []
    st.session_state.total = 0
    st.rerun()