from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

# Association table for many-to-many relationship between InventoryItem and Supplier
inventory_supplier_association = Table('inventory_supplier', Base.metadata,
    Column('item_id', Integer, ForeignKey('inventory_item.id')),
    Column('supplier_id', Integer, ForeignKey('supplier.id'))
)

class Company(Base):
    __tablename__ = 'company'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

class InventoryItem(Base):
    __tablename__ = 'inventory_item'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)
    quantity = Column(Integer)
    price_per_unit = Column(Float)
    company_id = Column(Integer, ForeignKey('company.id'), nullable=False)
    company = relationship('Company', back_populates='inventory_items')
    suppliers = relationship('Supplier', secondary=inventory_supplier_association, back_populates='inventory_items')

class Supplier(Base):
    __tablename__ = 'supplier'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    contact_info = Column(String)
    company_id = Column(Integer, ForeignKey('company.id'), nullable=False)
    company = relationship('Company', back_populates='suppliers')
    inventory_items = relationship('InventoryItem', secondary=inventory_supplier_association, back_populates='suppliers')

class Order(Base):
    __tablename__ = 'order'
    id = Column(Integer, primary_key=True)
    item_id = Column(Integer, ForeignKey('inventory_item.id'), nullable=False)
    quantity = Column(Integer)
    order_date = Column(String)
    company_id = Column(Integer, ForeignKey('company.id'))
    supplier_id = Column(Integer, ForeignKey('supplier.id'), nullable=False)
    inventory_item = relationship('InventoryItem', back_populates='orders')
    supplier = relationship('Supplier', back_populates='orders')

class DemandForecast(Base):
    __tablename__ = 'demand_forecast'
    id = Column(Integer, primary_key=True)
    item_id = Column(Integer, ForeignKey('inventory_item.id'), nullable=False)
    forecast_date = Column(String)
    expected_quantity = Column(Integer)
    company_id = Column(Integer, ForeignKey('company.id'))
    inventory_item = relationship('InventoryItem', back_populates='demand_forecasts')

class Route(Base):
    __tablename__ = 'route'
    id = Column(Integer, primary_key=True)
    start_location = Column(String)
    end_location = Column(String)
    distance = Column(Float)
    estimated_time_duration = Column(Float)
    company_id = Column(Integer, ForeignKey('company.id'))

class SupplierPerformanceMetric(Base):
    __tablename__ = 'supplier_performance_metric'
    id = Column(Integer, primary_key=True)
    supplier_id = Column(Integer, ForeignKey('supplier.id'), nullable=False)
    metric_name = Column(String)
    measurement_value = Column(Float)
    date_of_measurement = Column(String)
    company_id = Column(Integer, ForeignKey('company.id'))
    supplier = relationship('Supplier', back_populates='performance_metrics')

Company.inventory_items = relationship('InventoryItem', order_by=InventoryItem.id, back_populates='company')
Company.suppliers = relationship('Supplier', order_by=Supplier.id, back_populates='company')
InventoryItem.orders = relationship('Order', order_by=Order.id, back_populates='inventory_item')
Supplier.orders = relationship('Order', order_by=Order.id, back_populates='supplier')
InventoryItem.demand_forecasts = relationship('DemandForecast', order_by=DemandForecast.id, back_populates='inventory_item')
Supplier.performance_metrics = relationship('SupplierPerformanceMetric', order_by=SupplierPerformanceMetric.id, back_populates='supplier')