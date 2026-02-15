from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Supplier(Base):
    __tablename__ = 'suppliers'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    address = Column(String)
    email = Column(String)
    phone_number = Column(String)

    # Relationships
    parts = relationship("Part", back_populates="supplier")

class Part(Base):
    __tablename__ = 'parts'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price_per_unit = Column(Float)
    supplier_id = Column(Integer, ForeignKey('suppliers.id'))

    # Relationship
    supplier = relationship("Supplier", back_populates="parts")

class Inventory(Base):
    __tablename__ = 'inventory'

    id = Column(Integer, primary_key=True, index=True)
    quantity_on_hand = Column(Integer)
    last_update_date = Column(DateTime)

    # Relationships
    part_id = Column(Integer, ForeignKey('parts.id'))
    part = relationship("Part", back_populates="current_inventory")

class Demand(Base):
    __tablename__ = 'demands'

    id = Column(Integer, primary_key=True, index=True)
    predicted_quantity = Column(Integer)
    prediction_date = Column(DateTime)

    # Relationships
    part_id = Column(Integer, ForeignKey('parts.id'))
    part = relationship("Part", back_populates="predicted_demands")

class Part(Base):
    __tablename__ = 'parts'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price_per_unit = Column(Float)

    # Relationships
    current_inventory = relationship("Inventory", back_populates="part")
    predicted_demands = relationship("Demand", back_populates="part")
    supplier = relationship("Supplier", back_populates="parts")