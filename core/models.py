# core/models.py

from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Float)
    stock_quantity = Column(Integer)
    category_id = Column(Integer, ForeignKey('categories.id'))
    category = relationship("Category", back_populates="products")

class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    description = Column(String)
    products = relationship("Product", back_populates="category")

class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey('customers.id'))
    order_date = Column(DateTime)
    total_amount = Column(Float)
    status = Column(String)

class Customer(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    address = Column(String)

class Supplier(Base):
    __tablename__ = 'suppliers'
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    contact_info = Column(String)

class InventoryAdjustment(Base):
    __tablename__ = 'inventory_adjustments'
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity_change = Column(Integer)
    adjustment_date = Column(DateTime)
    reason = Column(String)

class DeliveryRoute(Base):
    __tablename__ = 'delivery_routes'
    id = Column(Integer, primary_key=True)
    start_point = Column(String)
    end_point = Column(String)
    distance = Column(Float)
    estimated_duration = Column(Float)

class SupplierPerformance(Base):
    __tablename__ = 'supplier_performance'
    id = Column(Integer, primary_key=True)
    supplier_id = Column(Integer, ForeignKey('suppliers.id'))
    performance_metric = Column(String)
    value = Column(Float)
    timestamp = Column(DateTime)