from vnpy.event import EventEngine
from vnpy.trader.engine import MainEngine
from vnpy.trader.ui import MainWindow, create_qapp

# 尝试导入常见的交易接口（Gateway）
try:
    from vnpy_ctp import CtpGateway
except ImportError:
    CtpGateway = None

try:
    from vnpy_xtp import XtpGateway
except ImportError:
    XtpGateway = None

# 尝试导入常见的策略和工具应用（App）
try:
    from vnpy_ctastrategy import CtaStrategyApp
except ImportError:
    CtaStrategyApp = None

try:
    from vnpy_ctabacktester import CtaBacktesterApp
except ImportError:
    CtaBacktesterApp = None

try:
    from vnpy_datamanager import DataManagerApp
except ImportError:
    DataManagerApp = None
    
try:
    from vnpy_riskmanager import RiskManagerApp
except ImportError:
    RiskManagerApp = None

def main():
    """Start VeighNa Trader with multiple modules"""
    qapp = create_qapp()

    event_engine = EventEngine()
    main_engine = MainEngine(event_engine)
    
    # 注册网关
    if CtpGateway:
        main_engine.add_gateway(CtpGateway)
    if XtpGateway:
        main_engine.add_gateway(XtpGateway)
        
    # 注册应用
    if CtaStrategyApp:
        main_engine.add_app(CtaStrategyApp)
    if CtaBacktesterApp:
        main_engine.add_app(CtaBacktesterApp)
    if DataManagerApp:
        main_engine.add_app(DataManagerApp)
    if RiskManagerApp:
        main_engine.add_app(RiskManagerApp)

    main_window = MainWindow(main_engine, event_engine)
    main_window.showMaximized()

    qapp.exec()

if __name__ == "__main__":
    main()
